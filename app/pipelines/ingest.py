from __future__ import annotations

from app.chunking.registry import get_chunker
from app.db import clear_strategy, insert_chunks
from app.embeddings import EmbeddingService
from app.loaders import load_documents


def ingest_documents(strategy: str, clear_existing: bool = True) -> int:
    documents = load_documents()
    chunker = get_chunker(strategy)
    embedding_service = EmbeddingService()
    all_chunks = []

    for document in documents:
        all_chunks.extend(chunker.chunk(document))

    if clear_existing:
        clear_strategy(strategy)

    vectors = embedding_service.embed_texts([chunk.storage_text for chunk in all_chunks])
    insert_chunks(all_chunks, vectors)
    return len(all_chunks)
