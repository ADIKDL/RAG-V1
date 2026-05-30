from __future__ import annotations

from app.chunking.base import BaseChunker, split_into_sentences
from app.models import Chunk, Document


class SlidingWindowChunker(BaseChunker):
    """Create overlapping sentence windows to preserve local continuity."""

    name = "sliding_window"

    def __init__(self, window_size: int = 4, stride: int = 2) -> None:
        self.window_size = window_size
        self.stride = stride

    def chunk(self, document: Document) -> list[Chunk]:
        sentences = split_into_sentences(document.text)
        chunks: list[Chunk] = []
        for start in range(0, len(sentences), self.stride):
            window = sentences[start : start + self.window_size]
            if not window:
                continue
            chunks.append(
                self.make_chunk(
                    document,
                    " ".join(window),
                    {
                        "window_size": self.window_size,
                        "stride": self.stride,
                        "start_sentence": start,
                        "end_sentence": start + len(window),
                    },
                )
            )
            if start + self.window_size >= len(sentences):
                break
        return chunks
