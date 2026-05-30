from __future__ import annotations

import re

from app.chunking.base import BaseChunker
from app.chunking.fixed_size import FixedSizeChunker
from app.chunking.sentence_based import SentenceBasedChunker
from app.models import Chunk, Document


class ModalitySpecificChunker(BaseChunker):
    """Apply different chunking rules to prose, lists, and code blocks."""

    name = "modality_specific"

    def __init__(self) -> None:
        self.prose_chunker = SentenceBasedChunker(3)
        self.code_chunker = FixedSizeChunker(80, 10)

    def chunk(self, document: Document) -> list[Chunk]:
        blocks = self._split_blocks(document.text)
        chunks: list[Chunk] = []
        for block_index, (block_type, block_text) in enumerate(blocks):
            block_document = Document(document.doc_id, document.title, block_text, document.metadata)
            if block_type == "code":
                source_chunks = self.code_chunker.chunk(block_document)
            elif block_type == "list":
                lines = [line.strip("- ").strip() for line in block_text.splitlines() if line.strip()]
                source_chunks = [
                    self.make_chunk(
                        document,
                        " ".join(lines),
                        {"block_type": "list", "block_index": block_index},
                    )
                ]
            else:
                source_chunks = self.prose_chunker.chunk(block_document)

            for child_index, child in enumerate(source_chunks):
                metadata = {
                    "block_type": block_type,
                    "block_index": block_index,
                    "child_index": child_index,
                }
                metadata.update(child.metadata)
                chunks.append(self.make_chunk(document, child.text, metadata))
        return chunks

    def _split_blocks(self, text: str) -> list[tuple[str, str]]:
        parts = re.split(r"(```.*?```)", text, flags=re.DOTALL)
        blocks: list[tuple[str, str]] = []
        for part in parts:
            stripped = part.strip()
            if not stripped:
                continue
            if stripped.startswith("```") and stripped.endswith("```"):
                blocks.append(("code", stripped.strip("`")))
            elif all(line.strip().startswith("-") for line in stripped.splitlines() if line.strip()):
                blocks.append(("list", stripped))
            else:
                blocks.append(("prose", stripped))
        return blocks
