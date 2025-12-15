"""Generation helpers for different RAG strategies."""

from __future__ import annotations

from typing import Any, Dict

from langchain_openai import ChatOpenAI

from .config import GenerationConfig


def build_generator(config: GenerationConfig) -> Dict[str, Any]:
    """Create a generator descriptor that notebooks can expand into chains."""

    llm = ChatOpenAI(model="gpt-4.1-mini", temperature=0.0, max_tokens=config.max_tokens)
    return {"strategy": config.strategy, "llm": llm}


def generate_answer(generator: Dict[str, Any], query: str, contexts: str) -> str:
    """Produce an answer from query + contexts using the configured strategy."""

    llm: ChatOpenAI = generator["llm"]
    prompt = (
        "You are a retrieval augmented assistant. Use the provided context to "
        "answer the question succinctly."
    )
    message = f"{prompt}\n\nContext:\n{contexts}\n\nQuestion: {query}"
    result = llm.invoke(message)
    return result.content
