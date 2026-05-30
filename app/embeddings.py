from __future__ import annotations

from functools import cached_property
from importlib import import_module


from app.config import settings


class EmbeddingService:
    """Thin wrapper around a local embedding model.

    A wrapper class keeps model-specific behavior out of the rest of the system,
    which is a useful software design habit for production RAG systems.
    """

    @cached_property
    def model(self):
        try:
            sentence_transformers = import_module("sentence_transformers")
        except ImportError as exc:
            raise RuntimeError(
                "sentence-transformers is not installed. Run `pip install -r requirements.txt` first."
            ) from exc
        return sentence_transformers.SentenceTransformer(settings.embedding_model)

    def embed_texts(self, texts: list[str]) -> list[list[float]]:
        vectors = self.model.encode(texts, normalize_embeddings=True)
        return [vector.tolist() for vector in vectors]

    def embed_query(self, query: str) -> list[float]:
        return self.embed_texts([query])[0]
