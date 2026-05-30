from __future__ import annotations

from app.chunking.base import BaseChunker, split_into_sentences
from app.models import Chunk, Document


class SentenceBasedChunker(BaseChunker):
    """Group nearby sentences into chunks.

    Sentence chunking preserves semantic boundaries better than raw fixed-size
    windows, especially for explanatory prose.
    """

    name = "sentence_based"

    def __init__(self, sentences_per_chunk: int = 3) -> None:
        self.sentences_per_chunk = sentences_per_chunk

    def chunk(self, document: Document) -> list[Chunk]:
        sentences = split_into_sentences(document.text)
        chunks: list[Chunk] = []
        for index in range(0, len(sentences), self.sentences_per_chunk):
            window = sentences[index : index + self.sentences_per_chunk]
            if not window:
                continue
            chunks.append(
                self.make_chunk(
                    document,
                    " ".join(window),
                    {
                        "sentences_per_chunk": self.sentences_per_chunk,
                        "start_sentence": index,
                        "end_sentence": index + len(window),
                    },
                )
            )
        return chunks
