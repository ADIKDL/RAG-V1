from __future__ import annotations

from app.chunking.base import BaseChunker, split_by_headings
from app.chunking.fixed_size import FixedSizeChunker
from app.models import Chunk, Document


class TopicBasedChunker(BaseChunker):
    """Use document headings as topic boundaries.

    This is a simple and very teachable form of topic-aware chunking. It is not a
    full topic model, but it demonstrates how document structure often signals a
    semantic topic shift.
    """

    name = "topic_basic"

    def __init__(self, max_section_words: int = 150) -> None:
        self.max_section_words = max_section_words
        self.fallback = FixedSizeChunker(chunk_size=max_section_words, overlap=20)

    def chunk(self, document: Document) -> list[Chunk]:
        sections = split_by_headings(document.text)
        chunks: list[Chunk] = []
        for section_index, (heading, body) in enumerate(sections):
            if len(body.split()) <= self.max_section_words:
                chunks.append(
                    self.make_chunk(
                        document,
                        body,
                        {
                            "topic_heading": heading,
                            "section_index": section_index,
                            "topic_boundary_source": "heading",
                        },
                    )
                )
            else:
                child_document = Document(document.doc_id, document.title, body, document.metadata)
                for child_index, child in enumerate(self.fallback.chunk(child_document)):
                    chunks.append(
                        self.make_chunk(
                            document,
                            child.text,
                            {
                                "topic_heading": heading,
                                "section_index": section_index,
                                "child_index": child_index,
                                "topic_boundary_source": "heading_plus_fixed_size",
                            },
                        )
                    )
        return chunks
