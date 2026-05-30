from __future__ import annotations

import json
from textwrap import dedent

import requests

from app.chunking.base import BaseChunker, split_into_sentences
from app.config import settings
from app.models import Chunk, Document


class AgenticDynamicChunker(BaseChunker):
    """Ask an LLM to suggest chunk boundaries, with a heuristic fallback.

    This chunker is included to teach a modern idea: chunking can itself be a
    model-guided decision instead of a fixed algorithm. If Ollama is not running,
    the project falls back to a rule-based approximation so the lab remains usable.
    """

    name = "agentic_dynamic"

    def chunk(self, document: Document) -> list[Chunk]:
        sentence_groups = self._ask_model_for_boundaries(document.text)
        if sentence_groups is None:
            sentence_groups = self._heuristic_groups(document.text)

        chunks: list[Chunk] = []
        for index, group in enumerate(sentence_groups):
            text = " ".join(group).strip()
            if not text:
                continue
            chunks.append(
                self.make_chunk(
                    document,
                    text,
                    {
                        "group_index": index,
                        "planner": "ollama" if self._ollama_available() else "heuristic",
                        "sentence_count": len(group),
                    },
                )
            )
        return chunks

    def _ask_model_for_boundaries(self, text: str) -> list[list[str]] | None:
        sentences = split_into_sentences(text)
        if not sentences:
            return []
        numbered = "\n".join(f"{index + 1}. {sentence}" for index, sentence in enumerate(sentences))
        prompt = dedent(
            f"""
            You are deciding chunk boundaries for a RAG system.
            Group the numbered sentences into coherent retrieval chunks.
            Return JSON only in this shape:
            {{"groups": [[1, 2], [3, 4, 5]]}}

            Sentences:
            {numbered}
            """
        ).strip()
        try:
            response = requests.post(
                f"{settings.ollama_base_url}/api/generate",
                json={"model": settings.ollama_model, "prompt": prompt, "stream": False},
                timeout=120,
            )
            response.raise_for_status()
            raw_text = response.json().get("response", "")
            parsed = json.loads(raw_text)
            groups = parsed.get("groups", [])
            return [[sentences[index - 1] for index in group if 1 <= index <= len(sentences)] for group in groups]
        except (requests.RequestException, json.JSONDecodeError, TypeError, ValueError):
            return None

    def _heuristic_groups(self, text: str) -> list[list[str]]:
        sentences = split_into_sentences(text)
        groups: list[list[str]] = []
        current: list[str] = []
        for sentence in sentences:
            current.append(sentence)
            should_break = (
                len(current) >= 3
                or sentence.endswith(":")
                or any(keyword in sentence.lower() for keyword in ["however", "in contrast", "for example"])
            )
            if should_break:
                groups.append(current)
                current = []
        if current:
            groups.append(current)
        return groups

    def _ollama_available(self) -> bool:
        try:
            response = requests.get(f"{settings.ollama_base_url}/api/tags", timeout=5)
            return response.ok
        except requests.RequestException:
            return False
