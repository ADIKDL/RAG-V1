from __future__ import annotations

from app.chunking.base import BaseChunker, split_by_headings
from app.chunking.fixed_size import FixedSizeChunker
from app.models import Chunk, Document


class HierarchicalChunker(BaseChunker):
    """Chunk first by section, then by smaller subchunks.

    This is useful when documents have a clear outline and you want retrieval to
    preserve where a chunk came from in the larger structure.
    """

    name = "hierarchical"

    def __init__(self, child_chunk_size: int = 100, child_overlap: int = 20) -> None:
        self.child_chunker = FixedSizeChunker(child_chunk_size, child_overlap)

    def chunk(self, document: Document) -> list[Chunk]:
        sections = split_by_headings(document.text)
        chunks: list[Chunk] = []
        for section_index, (heading, body) in enumerate(sections):
            section_document = Document(
                doc_id=document.doc_id,
                title=document.title,
                text=body,
                metadata=document.metadata,
            )
            children = self.child_chunker.chunk(section_document)
            for child_index, child in enumerate(children):
                contextual_text = f"Section: {heading}\n\n{child.text}"
                chunks.append(
                    self.make_chunk(
                        document,
                        child.text,
                        {
                            "section_heading": heading,
                            "section_index": section_index,
                            "child_index": child_index,
                            "hierarchy_level": "section_child",
                        },
                        context_text=contextual_text,
                    )
                )
        return chunks
