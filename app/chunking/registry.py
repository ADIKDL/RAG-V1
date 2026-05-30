from __future__ import annotations

from importlib import import_module

from app.chunking.base import BaseChunker


CHUNKER_PATHS: dict[str, tuple[str, str]] = {
    "fixed_size": ("app.chunking.fixed_size", "FixedSizeChunker"),
    "sentence_based": ("app.chunking.sentence_based", "SentenceBasedChunker"),
    "recursive": ("app.chunking.recursive", "RecursiveChunker"),
    "semantic": ("app.chunking.semantic", "SemanticChunker"),
    "sliding_window": ("app.chunking.sliding_window", "SlidingWindowChunker"),
    "hierarchical": ("app.chunking.hierarchical", "HierarchicalChunker"),
    "contextual": ("app.chunking.contextual", "ContextualChunker"),
    "topic_basic": ("app.chunking.topic_basic", "TopicBasedChunker"),
    "modality_specific": ("app.chunking.modality_specific", "ModalitySpecificChunker"),
    "agentic_dynamic": ("app.chunking.agentic_dynamic", "AgenticDynamicChunker"),
}


def get_chunker(name: str) -> BaseChunker:
    if name not in CHUNKER_PATHS:
        raise ValueError(f"Unknown chunking strategy: {name}")
    module_name, class_name = CHUNKER_PATHS[name]
    module = import_module(module_name)
    chunker_cls = getattr(module, class_name)
    return chunker_cls()


def list_chunkers() -> list[str]:
    return list(CHUNKER_PATHS)
