"""Minimal metric helpers for retrieval and generation evaluation."""

from __future__ import annotations

from typing import Iterable, List


def recall_at_k(relevant: Iterable[int], retrieved: Iterable[int], k: int) -> float:
    """Compute a simple recall@k over integer ids."""

    relevant_set = set(relevant)
    retrieved_k = list(retrieved)[:k]
    if not relevant_set:
        return 0.0
    hits = len(relevant_set.intersection(retrieved_k))
    return hits / len(relevant_set)


def bleu_like_score(reference: str, hypothesis: str) -> float:
    """Placeholder for generation metrics; returns token overlap ratio."""

    ref_tokens = reference.split()
    hyp_tokens = hypothesis.split()
    if not ref_tokens or not hyp_tokens:
        return 0.0
    overlap = len(set(ref_tokens).intersection(hyp_tokens))
    return overlap / len(ref_tokens)


def summarize_retrieval(relevants: List[Iterable[int]], retrieved: List[Iterable[int]], k: int) -> float:
    """Average recall@k across a batch of queries."""

    scores = [recall_at_k(rel, ret, k) for rel, ret in zip(relevants, retrieved)]
    return sum(scores) / len(scores) if scores else 0.0
