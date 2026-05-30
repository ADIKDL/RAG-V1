from __future__ import annotations

import re
from abc import ABC, abstractmethod
from uuid import uuid4

from app.models import Chunk, Document


def split_into_sentences(text: str) -> list[str]:
    """A light sentence splitter that avoids external NLP dependencies.

    For learning purposes this is enough to show the idea. In production, you may
    want a stronger segmenter for edge cases like abbreviations and titles.
    """

    cleaned = re.sub(r"\s+", " ", text).strip()
    if not cleaned:
        return []
    parts = re.split(r"(?<=[.!?])\s+", cleaned)
    return [part.strip() for part in parts if part.strip()]


def split_by_headings(text: str) -> list[tuple[str, str]]:
    """Split markdown-like text into sections keyed by heading."""

    sections: list[tuple[str, str]] = []
    current_heading = "Introduction"
    current_lines: list[str] = []
    for line in text.splitlines():
        if line.startswith("#"):
            if current_lines:
                sections.append((current_heading, "\n".join(current_lines).strip()))
                current_lines = []
            current_heading = line.lstrip("# ").strip() or "Untitled Section"
        else:
            current_lines.append(line)
    if current_lines:
        sections.append((current_heading, "\n".join(current_lines).strip()))
    return [(heading, body) for heading, body in sections if body]


def approximate_tokens(text: str) -> int:
    return max(1, len(text.split()))


class BaseChunker(ABC):
    name: str = "base"

    @abstractmethod
    def chunk(self, document: Document) -> list[Chunk]:
        raise NotImplementedError

    def make_chunk(
        self,
        document: Document,
        text: str,
        metadata: dict,
        context_text: str | None = None,
    ) -> Chunk:
        return Chunk(
            chunk_id=f"{self.name}-{document.doc_id}-{uuid4().hex[:12]}",
            doc_id=document.doc_id,
            strategy=self.name,
            text=text.strip(),
            context_text=context_text.strip() if context_text else None,
            metadata=metadata,
        )
