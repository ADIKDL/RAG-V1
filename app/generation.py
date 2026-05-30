from __future__ import annotations

from textwrap import dedent

import requests

from app.config import settings
from app.models import SearchResult


class Generator:
    """Simple Ollama-backed generator with a safe local fallback."""

    def build_prompt(self, question: str, context_chunks: list[SearchResult]) -> str:
        context = "\n\n".join(
            f"[Chunk {index}]\n{item.context_text or item.text}"
            for index, item in enumerate(context_chunks, start=1)
        )
        return dedent(
            f"""
            You are a teaching assistant for a Retrieval-Augmented Generation project.
            Answer the question using only the retrieved context. If the context is
            not enough, say so clearly.

            Question:
            {question}

            Retrieved context:
            {context}
            """
        ).strip()

    def generate(self, question: str, context_chunks: list[SearchResult]) -> str:
        prompt = self.build_prompt(question, context_chunks)
        try:
            response = requests.post(
                f"{settings.ollama_base_url}/api/generate",
                json={
                    "model": settings.ollama_model,
                    "prompt": prompt,
                    "stream": False,
                },
                timeout=120,
            )
            response.raise_for_status()
            return response.json().get("response", "No response returned by Ollama.")
        except requests.RequestException:
            return (
                "Ollama is not available, so this project is returning a retrieval-only "
                "teaching fallback. Review the retrieved chunks below to study how the "
                "selected chunking strategy affects context quality."
            )
