import openai
import time
from app.llm.anonymizer import Anonymizer
from llmops.langfuse.sender import LangfuseSender

class LLMWrapper:
    def __init__(self):
        self.client = openai.OpenAI()
        self.anonymizer = Anonymizer()
        self.langfuse = LangfuseSender()

    def call(self, messages: list, trace_id: str, model: str = "gpt-3.5-turbo") -> dict:
        """
        LLM呼び出し with 記録
        """
        start_time = time.time()

        # 匿名化
        anonymized_messages = []
        for msg in messages:
            anonymized_messages.append({
                "role": msg["role"],
                "content": self.anonymizer.anonymize_text(msg["content"])
            })

        # LLM呼び出し
        response = self.client.chat.completions.create(
            model=model,
            messages=anonymized_messages
        )

        end_time = time.time()
        latency = end_time - start_time

        # トークン計算（簡易）
        tokens = len(str(messages)) + len(response.choices[0].message.content)

        # コスト計算（簡易）
        cost = tokens * 0.0001

        # Langfuse送信
        self.langfuse.send_llm_call(
            trace_id=trace_id,
            model=model,
            tokens=tokens,
            latency=latency,
            cost=cost
        )

        return {
            "content": response.choices[0].message.content,
            "tokens": tokens,
            "latency": latency,
            "cost": cost
        }