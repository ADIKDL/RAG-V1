from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass(slots=True)
class Document:
    """Represents a source document before chunking."""

    doc_id: str
    title: str
    text: str
    metadata: dict[str, Any] = field(default_factory=dict)


@dataclass(slots=True)
class Chunk:
    """Represents a chunk produced by a chunking strategy.

    The `context_text` field lets some strategies keep extra context without
    losing the original chunk text. This is useful for contextual and
    hierarchical chunking experiments.
    """

    chunk_id: str
    doc_id: str
    strategy: str
    text: str
    metadata: dict[str, Any] = field(default_factory=dict)
    context_text: str | None = None

    @property
    def storage_text(self) -> str:
        return self.context_text or self.text


@dataclass(slots=True)
class SearchResult:
    """Represents one retrieved chunk plus its similarity score."""

    chunk_id: str
    doc_id: str
    strategy: str
    text: str
    context_text: str | None
    metadata: dict[str, Any]
    distance: float
