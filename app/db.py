from __future__ import annotations

import json
from importlib import import_module
from contextlib import contextmanager
from typing import Any, Iterator

from psycopg import connect

from app.config import settings
from app.models import Chunk, SearchResult


@contextmanager
def get_connection() -> Iterator:
    """Create a PostgreSQL connection and register vector support.

    Using a context manager keeps database usage readable for beginners and
    ensures connections close cleanly even if a command fails.
    """

    conn = connect(settings.postgres_dsn)
    try:
        register_vector = import_module("pgvector.psycopg").register_vector
        register_vector(conn)
    except ImportError as exc:
        raise RuntimeError(
            "pgvector is not installed. Run `pip install -r requirements.txt` first."
        ) from exc
    try:
        yield conn
    finally:
        conn.close()


def _row_to_result(row: tuple[Any, ...]) -> SearchResult:
    return SearchResult(
        chunk_id=row[0],
        doc_id=row[1],
        strategy=row[2],
        text=row[3],
        context_text=row[4],
        metadata=row[5],
        distance=row[6],
    )


def init_db() -> None:
    """Create the tables used by the educational RAG application."""

    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("CREATE EXTENSION IF NOT EXISTS vector")
            cur.execute(
                """
                CREATE TABLE IF NOT EXISTS rag_chunks (
                    chunk_id TEXT PRIMARY KEY,
                    doc_id TEXT NOT NULL,
                    strategy TEXT NOT NULL,
                    text TEXT NOT NULL,
                    context_text TEXT,
                    metadata JSONB NOT NULL DEFAULT '{}'::jsonb,
                    embedding vector(384) NOT NULL
                )
                """
            )
            cur.execute(
                """
                CREATE INDEX IF NOT EXISTS rag_chunks_strategy_idx
                ON rag_chunks (strategy)
                """
            )
            cur.execute(
                """
                CREATE INDEX IF NOT EXISTS rag_chunks_embedding_idx
                ON rag_chunks USING ivfflat (embedding vector_cosine_ops)
                WITH (lists = 100)
                """
            )
        conn.commit()


def clear_strategy(strategy: str) -> None:
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("DELETE FROM rag_chunks WHERE strategy = %s", (strategy,))
        conn.commit()


def insert_chunks(chunks: list[Chunk], embeddings: list[list[float]]) -> None:
    """Insert chunk and embedding pairs into PostgreSQL.

    The chunk objects contain the teaching metadata, while the embedding vectors
    power similarity search.
    """

    rows = [
        (
            chunk.chunk_id,
            chunk.doc_id,
            chunk.strategy,
            chunk.text,
            chunk.context_text,
            json.dumps(chunk.metadata),
            embedding,
        )
        for chunk, embedding in zip(chunks, embeddings, strict=True)
    ]
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.executemany(
                """
                INSERT INTO rag_chunks (
                    chunk_id, doc_id, strategy, text, context_text, metadata, embedding
                ) VALUES (%s, %s, %s, %s, %s, %s::jsonb, %s)
                ON CONFLICT (chunk_id) DO UPDATE SET
                    doc_id = EXCLUDED.doc_id,
                    strategy = EXCLUDED.strategy,
                    text = EXCLUDED.text,
                    context_text = EXCLUDED.context_text,
                    metadata = EXCLUDED.metadata,
                    embedding = EXCLUDED.embedding
                """,
                rows,
            )
        conn.commit()


def search_chunks(
    strategy: str,
    query_embedding: list[float],
    top_k: int,
) -> list[SearchResult]:
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                SELECT
                    chunk_id,
                    doc_id,
                    strategy,
                    text,
                    context_text,
                    metadata,
                    embedding <=> %s AS distance
                FROM rag_chunks
                WHERE strategy = %s
                ORDER BY embedding <=> %s
                LIMIT %s
                """,
                (query_embedding, strategy, query_embedding, top_k),
            )
            rows = cur.fetchall()
    return [_row_to_result(row) for row in rows]


def list_strategies() -> list[str]:
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT DISTINCT strategy FROM rag_chunks ORDER BY strategy")
            rows = cur.fetchall()
    return [row[0] for row in rows]
