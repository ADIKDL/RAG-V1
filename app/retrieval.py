from __future__ import annotations

from app.config import settings
from app.db import search_chunks
from app.embeddings import EmbeddingService
from app.models import SearchResult


class Retriever:
    def __init__(self, embedding_service: EmbeddingService | None = None) -> None:
        self.embedding_service = embedding_service or EmbeddingService()

    def retrieve(
        self,
        question: str,
        strategy: str,
        top_k: int | None = None,
    ) -> list[SearchResult]:
        query_vector = self.embedding_service.embed_query(question)
        return search_chunks(strategy, query_vector, top_k or settings.default_top_k)
