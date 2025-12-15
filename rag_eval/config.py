"""Configuration objects used across preprocessing, retrieval, and generation."""

from dataclasses import dataclass, field
from typing import Literal


@dataclass
class PreprocessConfig:
    normalize_unicode: bool = True
    remove_html: bool = True
    chunk_strategy: Literal["fixed", "semantic"] = "fixed"
    chunk_size: int = 512
    chunk_overlap: int = 64


@dataclass
class RetrievalConfig:
    strategy: Literal[
        "bm25",
        "dense",
        "hybrid",
        "dense_rerank",
        "llm_rerank",
        "query_rewrite",
        "parent_page",
        "graph_rag",
    ] = "hybrid"
    top_k: int = 20
    rerank_top_k: int = 5


@dataclass
class GenerationConfig:
    strategy: Literal["plain_rag", "self_rag", "agentic", "rag_reasoning"] = "plain_rag"
    max_tokens: int = 512


@dataclass
class EvalConfig:
    preprocess: PreprocessConfig = field(default_factory=PreprocessConfig)
    retrieval: RetrievalConfig = field(default_factory=RetrievalConfig)
    generation: GenerationConfig = field(default_factory=GenerationConfig)


DEFAULT_CONFIG = EvalConfig()
