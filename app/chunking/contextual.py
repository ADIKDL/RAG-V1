from __future__ import annotations

from app.chunking.base import BaseChunker, split_by_headings
from app.chunking.sentence_based import SentenceBasedChunker
from app.models import Chunk, Document


class ContextualChunker(BaseChunker):
    """Attach nearby document context to each chunk.

    The chunk text remains small, but the embedded text can include heading or
    neighboring context that helps retrieval.
    """

    name = "contextual"

    def __init__(self, sentences_per_chunk: int = 2) -> None:
        self.child_chunker = SentenceBasedChunker(sentences_per_chunk)

    def chunk(self, document: Document) -> list[Chunk]:
        sections = split_by_headings(document.text)
        chunks: list[Chunk] = []
        for section_index, (heading, body) in enumerate(sections):
            child_document = Document(document.doc_id, document.title, body, document.metadata)
            section_chunks = self.child_chunker.chunk(child_document)
            for child_index, chunk in enumerate(section_chunks):
                previous_text = section_chunks[child_index - 1].text if child_index > 0 else ""
                next_text = (
                    section_chunks[child_index + 1].text
                    if child_index + 1 < len(section_chunks)
                    else ""
                )
                context_text = (
                    f"Title: {document.title}\nSection: {heading}\n"
                    f"Previous: {previous_text}\nCurrent: {chunk.text}\nNext: {next_text}"
                )
                chunks.append(
                    self.make_chunk(
                        document,
                        chunk.text,
                        {
                            "section_heading": heading,
                            "section_index": section_index,
                            "child_index": child_index,
                            "contextual_neighbors": True,
                        },
                        context_text=context_text,
                    )
                )
        return chunks
