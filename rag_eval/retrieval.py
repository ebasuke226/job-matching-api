"""Retrieval pipeline helpers for Qdrant + BEIR datasets."""

from __future__ import annotations

from typing import Any, Dict, Iterable, List

from qdrant_client import QdrantClient

from .config import RetrievalConfig


def build_retriever(client: QdrantClient, collection: str, config: RetrievalConfig) -> Dict[str, Any]:
    """Return a retrieval plan based on the configured strategy.

    The structure is intentionally simple so notebooks can swap implementations
    without changing evaluation code.
    """

    strategy = config.strategy
    base = {"collection": collection, "top_k": config.top_k}

    if strategy == "bm25":
        return {**base, "type": "bm25"}
    if strategy == "dense":
        return {**base, "type": "dense"}
    if strategy == "hybrid":
        return {**base, "type": "hybrid", "rerank_top_k": config.rerank_top_k}
    if strategy == "dense_rerank":
        return {**base, "type": "dense_rerank", "rerank_top_k": config.rerank_top_k}
    if strategy == "llm_rerank":
        return {**base, "type": "llm_rerank", "rerank_top_k": config.rerank_top_k}
    if strategy == "query_rewrite":
        return {**base, "type": "query_rewrite"}
    if strategy == "parent_page":
        return {**base, "type": "parent_page"}
    if strategy == "graph_rag":
        return {**base, "type": "graph_rag"}

    raise ValueError(f"Unsupported retrieval strategy: {strategy}")


def search(client: QdrantClient, retriever: Dict[str, Any], query: str) -> List[Dict[str, Any]]:
    """Dispatch search based on the lightweight retriever descriptor."""

    # For now this is a stub that returns an empty list, allowing notebooks to
    # plug in concrete implementations (BM25, dense, rerank, etc.).
    _ = client  # silence unused warnings until implementations are added
    _ = retriever
    _ = query
    return []
