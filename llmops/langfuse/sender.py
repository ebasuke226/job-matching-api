import langfuse
from langfuse.api.resources.commons.types.observation import Observation

class LangfuseSender:
    def __init__(self):
        self.client = langfuse.Langfuse(
            public_key="your_public_key",
            secret_key="your_secret_key",
            host="http://localhost:3000"  # ローカルLangfuse
        )

    def send_trace(self, trace_id: str, session_id: str, input_data: str, output_data: str):
        """
        trace送信
        """
        trace = self.client.trace(
            id=trace_id,
            name="chat_turn",
            input=input_data,
            output=output_data,
            metadata={"session_id": session_id}
        )

    def send_span(self, span_id: str, trace_id: str, name: str, input_data: str, output_data: str):
        """
        span送信
        """
        span = self.client.span(
            id=span_id,
            trace_id=trace_id,
            name=name,
            input=input_data,
            output=output_data
        )

    def send_llm_call(self, trace_id: str, model: str, tokens: int, latency: float, cost: float):
        """
        LLM call送信
        """
        generation = self.client.generation(
            trace_id=trace_id,
            name="llm_call",
            model=model,
            usage={"tokens": tokens},
            latency=latency,
            cost=cost
        )