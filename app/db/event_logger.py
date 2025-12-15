from sqlalchemy.orm import Session
from app.db.models import Event
import json
from datetime import datetime

def log_event(db: Session, event_type: str, trace_id: str = None, span_id: str = None,
              session_id: str = None, user_key: str = None, data: dict = None):
    """
    eventログ書き込み
    """
    event = Event(
        event_type=event_type,
        trace_id=trace_id,
        span_id=span_id,
        session_id=session_id,
        user_key=user_key,
        data=json.dumps(data) if data else None
    )
    db.add(event)
    db.commit()