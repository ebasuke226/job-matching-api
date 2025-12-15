from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel
from app.agents.graph import run_agent
from app.db.event_logger import log_event
import uuid

router = APIRouter()

class ChatRequest(BaseModel):
    session_id: str
    message: str
    rag_enabled: bool = True

class ChatResponse(BaseModel):
    recommendations: list
    additional_questions: list
    trace_id: str

@router.post("/v1/chat", response_model=ChatResponse)
async def chat(request: ChatRequest, db: Session):
    """
    チャットエンドポイント
    - LangGraph実行
    - 推薦・質問返却
    - eventログ記録
    """
    try:
        trace_id = str(uuid.uuid4())

        # eventログ: trace start
        log_event(db, "trace", trace_id=trace_id, session_id=request.session_id, data={"status": "running"})

        # LangGraph実行
        result = run_agent(request.message, request.session_id, trace_id, request.rag_enabled, db)

        # eventログ: trace end
        log_event(db, "trace", trace_id=trace_id, session_id=request.session_id, data={"status": "completed"})

        return ChatResponse(
            recommendations=result["recommendations"],
            additional_questions=result["additional_questions"],
            trace_id=trace_id
        )

    except Exception as e:
        log_event(db, "trace", trace_id=trace_id, session_id=request.session_id, data={"status": "failed", "error": str(e)})
        raise HTTPException(status_code=500, detail="Chat failed")