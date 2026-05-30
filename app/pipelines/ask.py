from __future__ import annotations

from app.generation import Generator
from app.retrieval import Retriever


def ask_question(question: str, strategy: str, top_k: int) -> dict:
    retriever = Retriever()
    generator = Generator()
    retrieved = retriever.retrieve(question, strategy, top_k)
    answer = generator.generate(question, retrieved)
    return {
        "question": question,
        "strategy": strategy,
        "answer": answer,
        "retrieved_chunks": retrieved,
    }
