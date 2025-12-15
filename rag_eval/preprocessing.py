"""Utilities for preparing BEIR documents before indexing."""

from __future__ import annotations

import re
import unicodedata
from typing import Iterable, List

from .config import PreprocessConfig


def normalize_text(text: str, config: PreprocessConfig) -> str:
    """Apply lightweight normalization based on the config."""

    if config.normalize_unicode:
        text = unicodedata.normalize("NFKC", text)
    if config.remove_html:
        text = re.sub(r"<[^>]+>", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def chunk_text(text: str, config: PreprocessConfig) -> List[str]:
    """Split text into overlapping chunks using a fixed window strategy."""

    if config.chunk_strategy != "fixed":
        # Placeholder for semantic/LLM chunking implementations.
        return [text]

    tokens = text.split()
    chunks: List[str] = []
    step = max(config.chunk_size - config.chunk_overlap, 1)
    for i in range(0, len(tokens), step):
        chunk = " ".join(tokens[i : i + config.chunk_size])
        if chunk:
            chunks.append(chunk)
    return chunks


def preprocess_documents(docs: Iterable[str], config: PreprocessConfig) -> List[List[str]]:
    """Normalize and chunk each document, returning per-document chunks."""

    processed: List[List[str]] = []
    for doc in docs:
        normalized = normalize_text(doc, config)
        processed.append(chunk_text(normalized, config))
    return processed
