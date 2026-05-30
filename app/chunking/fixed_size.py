from __future__ import annotations

from app.chunking.base import BaseChunker
from app.models import Chunk, Document


class FixedSizeChunker(BaseChunker):
    """Split text into equally sized word windows with overlap.

    This is the easiest chunker to understand and a useful baseline for all
    later comparisons.
    """

    name = "fixed_size"

    def __init__(self, chunk_size: int = 120, overlap: int = 30) -> None:
        self.chunk_size = chunk_size
        self.overlap = overlap

    def chunk(self, document: Document) -> list[Chunk]:
        words = document.text.split()
        chunks: list[Chunk] = []
        step = max(1, self.chunk_size - self.overlap)
        for start in range(0, len(words), step):
            window = words[start : start + self.chunk_size]
            if not window:
                continue
            chunks.append(
                self.make_chunk(
                    document,
                    " ".join(window),
                    {
                        "chunk_size_words": self.chunk_size,
                        "overlap_words": self.overlap,
                        "start_word": start,
                        "end_word": start + len(window),
                    },
                )
            )
            if start + self.chunk_size >= len(words):
                break
        return chunks
