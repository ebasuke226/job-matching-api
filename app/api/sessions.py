from fastapi import APIRouter, HTTPException
from sqlalchemy.orm import Session
from app.db.models import Session as DBSession, User
import uuid
from app.db.event_logger import log_event

router = APIRouter()

@router.post("/v1/sessions")
async def create_session(db: Session):
    """
    新しいセッションを作成
    - 匿名user_key生成
    - session_id生成
    - DBに保存
    - eventログ記録
    """
    try:
        user_key = str(uuid.uuid4())
        session_id = str(uuid.uuid4())

        # User作成（存在しなければ）
        user = User(user_key=user_key)
        db.add(user)
        db.commit()

        # Session作成
        db_session = DBSession(session_id=session_id, user_key=user_key)
        db.add(db_session)
        db.commit()

        # eventログ
        log_event(db, "trace", session_id=session_id, user_key=user_key, data={"status": "started"})

        return {"session_id": session_id, "user_key": user_key}

    except Exception as e:
        db.rollback()
        log_event(db, "trace", session_id=session_id, user_key=user_key, data={"status": "failed", "error": str(e)})
        raise HTTPException(status_code=500, detail="Session creation failed")