from sqlalchemy.orm import Session
from app.db.models import Event
from llmops.langfuse.sender import LangfuseSender
from llmops.phoenix.evaluator import PhoenixEvaluator
from llmops.mlflow.tracker import MLflowTracker
import json

class LogIntegrator:
    def __init__(self):
        self.langfuse = LangfuseSender()
        self.phoenix = PhoenixEvaluator()
        self.mlflow = MLflowTracker()

    def process_events(self, db: Session):
        """
        eventログを処理し、各ツールに送信
        """
        events = db.query(Event).filter(Event.processed == False).all()

        for event in events:
            data = json.loads(event.data) if event.data else {}

            if event.event_type == "trace":
                self.langfuse.send_trace(
                    trace_id=event.trace_id,
                    session_id=event.session_id,
                    input_data=data.get("input_digest", ""),
                    output_data=data.get("output_digest", "")
                )

            elif event.event_type == "llm_call":
                self.langfuse.send_llm_call(
                    trace_id=event.trace_id,
                    model=data.get("model", "gpt-3.5"),
                    tokens=data.get("tokens", 0),
                    latency=data.get("latency", 0.0),
                    cost=data.get("cost", 0.0)
                )

            # 評価結果の場合
            elif event.event_type == "eval_result":
                self.mlflow.log_evaluation_results(data)

            # 処理済みマーク
            event.processed = True
            db.commit()