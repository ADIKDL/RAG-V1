from __future__ import annotations

import numpy as np

from app.chunking.base import BaseChunker, split_into_sentences
from app.embeddings import EmbeddingService
from app.models import Chunk, Document


class SemanticChunker(BaseChunker):
    """Merge sentences while their embeddings remain semantically close."""

    name = "semantic"

    def __init__(self, similarity_threshold: float = 0.72) -> None:
        self.similarity_threshold = similarity_threshold
        self.embedding_service = EmbeddingService()

    def chunk(self, document: Document) -> list[Chunk]:
        sentences = split_into_sentences(document.text)
        if not sentences:
            return []
        embeddings = self.embedding_service.embed_texts(sentences)
        chunks: list[Chunk] = []
        current_sentences = [sentences[0]]
        current_vectors = [embeddings[0]]

        for sentence, vector in zip(sentences[1:], embeddings[1:], strict=True):
            centroid = np.mean(np.array(current_vectors), axis=0)
            similarity = float(np.dot(centroid, np.array(vector)))
            if similarity >= self.similarity_threshold:
                current_sentences.append(sentence)
                current_vectors.append(vector)
            else:
                chunks.append(
                    self.make_chunk(
                        document,
                        " ".join(current_sentences),
                        {
                            "similarity_threshold": self.similarity_threshold,
                            "sentence_count": len(current_sentences),
                        },
                    )
                )
                current_sentences = [sentence]
                current_vectors = [vector]

        chunks.append(
            self.make_chunk(
                document,
                " ".join(current_sentences),
                {
                    "similarity_threshold": self.similarity_threshold,
                    "sentence_count": len(current_sentences),
                },
            )
        )
        return chunks
