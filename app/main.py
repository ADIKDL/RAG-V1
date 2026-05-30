from __future__ import annotations

import argparse
import json

from app.chunking.registry import list_chunkers
from app.config import settings
from app.db import init_db
from app.pipelines.ask import ask_question
from app.pipelines.compare import compare_strategies
from app.pipelines.ingest import ingest_documents


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Educational RAG lab CLI")
    subparsers = parser.add_subparsers(dest="command", required=True)

    subparsers.add_parser("init-db", help="Create PostgreSQL tables and pgvector extension")

    ingest_parser = subparsers.add_parser("ingest", help="Chunk, embed, and store documents")
    ingest_parser.add_argument("--strategy", choices=list_chunkers(), required=True)

    ask_parser = subparsers.add_parser("ask", help="Retrieve chunks and generate an answer")
    ask_parser.add_argument("--strategy", choices=list_chunkers(), required=True)
    ask_parser.add_argument("--question", required=True)
    ask_parser.add_argument("--top-k", type=int, default=settings.default_top_k)

    compare_parser = subparsers.add_parser("compare", help="Run the comparison workflow")
    compare_parser.add_argument("--top-k", type=int, default=3)

    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    if args.command == "init-db":
        init_db()
        print("Database initialized.")
        return

    if args.command == "ingest":
        count = ingest_documents(args.strategy)
        print(f"Ingested {count} chunks using strategy '{args.strategy}'.")
        return

    if args.command == "ask":
        result = ask_question(args.question, args.strategy, args.top_k)
        print(f"Question: {result['question']}")
        print(f"Strategy: {result['strategy']}")
        print(f"Answer: {result['answer']}")
        print("Retrieved chunks:")
        for index, chunk in enumerate(result["retrieved_chunks"], start=1):
            print(f"  {index}. distance={chunk.distance:.4f} doc={chunk.doc_id}")
            print(f"     {chunk.text}")
        return

    if args.command == "compare":
        rows = compare_strategies(top_k=args.top_k)
        print(json.dumps(rows, indent=2))
        return


if __name__ == "__main__":
    main()
