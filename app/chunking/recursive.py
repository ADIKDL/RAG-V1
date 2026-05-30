from __future__ import annotations

from app.chunking.base import BaseChunker, approximate_tokens
from app.models import Chunk, Document


class RecursiveChunker(BaseChunker):
    """Recursively tries larger to smaller separators.

    This mirrors a very common production approach: try to preserve structure
    first, then fall back to smaller boundaries only when needed.
    """

    name = "recursive"

    def __init__(self, max_words: int = 140) -> None:
        self.max_words = max_words
        self.separators = ["\n\n", "\n", ". ", " "]

    def chunk(self, document: Document) -> list[Chunk]:
        parts = self._split_recursively(document.text, self.separators)
        chunks: list[Chunk] = []
        for index, part in enumerate(parts):
            if not part.strip():
                continue
            chunks.append(
                self.make_chunk(
                    document,
                    part,
                    {
                        "max_words": self.max_words,
                        "chunk_index": index,
                        "word_count": approximate_tokens(part),
                    },
                )
            )
        return chunks

    def _split_recursively(self, text: str, separators: list[str]) -> list[str]:
        text = text.strip()
        if approximate_tokens(text) <= self.max_words or not separators:
            return [text]
        separator = separators[0]
        if separator == " ":
            words = text.split()
            return [" ".join(words[i : i + self.max_words]) for i in range(0, len(words), self.max_words)]

        pieces = [piece.strip() for piece in text.split(separator) if piece.strip()]
        if len(pieces) == 1:
            return self._split_recursively(text, separators[1:])

        merged: list[str] = []
        buffer = ""
        joiner = separator if separator != ". " else ". "
        for piece in pieces:
            candidate = piece if not buffer else f"{buffer}{joiner}{piece}"
            if approximate_tokens(candidate) <= self.max_words:
                buffer = candidate
            else:
                if buffer:
                    merged.extend(self._split_recursively(buffer, separators[1:]))
                buffer = piece
        if buffer:
            merged.extend(self._split_recursively(buffer, separators[1:]))
        return merged
