from fastapi import APIRouter, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from app.db.models import UserAction
from app.db.event_logger import log_event

router = APIRouter()

class ActionRequest(BaseModel):
    session_id: str
    job_id: int
    action: str  # like, skip, click, apply_click, bookmark
    dwell_ms: int = 0

@router.post("/v1/actions")
async def record_action(request: ActionRequest, db: Session):
    """
    ユーザーアクション記録
    - DB保存
    - eventログ記録
    """
    try:
        # UserAction保存
        action = UserAction(
            session_id=request.session_id,
            job_id=request.job_id,
            action_type=request.action,
            dwell_ms=request.dwell_ms
        )
        db.add(action)
        db.commit()

        # eventログ
        log_event(db, "user_action", session_id=request.session_id, data={
            "action": request.action,
            "job_id": request.job_id,
            "dwell_ms": request.dwell_ms
        })

        return {"status": "recorded"}

    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail="Action recording failed")