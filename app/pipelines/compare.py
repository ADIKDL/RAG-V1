from __future__ import annotations

from app.chunking.registry import list_chunkers
from app.pipelines.ask import ask_question
from app.pipelines.ingest import ingest_documents


DEFAULT_QUESTIONS = [
    "Why does chunk overlap matter in retrieval?",
    "How does semantic chunking differ from fixed-size chunking?",
    "When would a hierarchical chunking strategy help?",
]


def compare_strategies(questions: list[str] | None = None, top_k: int = 3) -> list[dict]:
    questions = questions or DEFAULT_QUESTIONS
    comparison_rows: list[dict] = []
    for strategy in list_chunkers():
        chunk_count = ingest_documents(strategy)
        for question in questions:
            result = ask_question(question, strategy, top_k)
            comparison_rows.append(
                {
                    "strategy": strategy,
                    "question": question,
                    "chunk_count": chunk_count,
                    "top_hit": result["retrieved_chunks"][0].text if result["retrieved_chunks"] else "",
                    "answer": result["answer"],
                }
            )
    return comparison_rows
