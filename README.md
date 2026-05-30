# Educational RAG Lab

This project is a hands-on Retrieval-Augmented Generation (RAG) learning lab built with Python, PostgreSQL, and `pgvector`.

The goal is not only to run a RAG pipeline, but to understand *why* each step exists and how chunking strategy changes retrieval quality.

## What you will learn

- What a RAG system is and how retrieval improves generation
- How a vector database works inside PostgreSQL with `pgvector`
- How documents move through ingestion, chunking, embedding, storage, retrieval, and answer generation
- How many chunking strategies behave differently on the same documents
- How to compare chunking methods using one shared evaluation flow

## Chunking strategies included

- Fixed-size chunking
- Sentence-based chunking
- Recursive chunking
- Semantic chunking
- Sliding-window chunking
- Hierarchical chunking
- Contextual chunking
- Topic/basic chunking
- Modality-specific chunking
- Agentic / AI-driven dynamic chunking

## Stack choices

- Python 3.11
- PostgreSQL in Docker using `pgvector`
- Local embeddings with `sentence-transformers`
- Optional local generation with Ollama
- CLI-first workflow with educational docs and notebooks

## Quick start

1. Copy the environment file.

```bash
copy .env.example .env
```

2. Create and activate a virtual environment.

```bash
python -m venv .venv
.venv\Scripts\activate
```

3. Install dependencies.

```bash
pip install -r requirements.txt
```

4. Start PostgreSQL.

```bash
docker compose up -d
```

5. Initialize the database schema.

```bash
python -m app.main init-db
```

6. Ingest the example documents with a chunking strategy.

```bash
python -m app.main ingest --strategy fixed_size
```

7. Ask a question.

```bash
python -m app.main ask --strategy fixed_size --question "Why does chunk overlap matter in RAG?"
```

8. Compare chunking strategies.

```bash
python -m app.main compare
```

## Local setup notes

- `.env.example` is the template you commit.
- `.env` is your local runtime configuration and is ignored by Git.
- `.venv/` is your local Python environment and is also ignored by Git.

## Recommended learning path

1. Read `docs/01-what-is-rag.md`
2. Read `docs/04-rag-pipeline-walkthrough.md`
3. Run `fixed_size` and inspect the stored chunks
4. Compare `fixed_size`, `sentence_based`, and `recursive`
5. Move to `semantic`, `hierarchical`, and `agentic_dynamic`
6. Read `docs/06-chunking-strategy-comparison.md`

## Project structure

- `app/` application code
- `app/chunking/` chunking strategies
- `app/pipelines/` ingestion, asking, and comparison flows
- `data/` source documents for the lab
- `docs/` learning documents
- `tests/` small correctness tests for chunkers
- `notebooks/` notebook guidance and extension ideas

## Notes about advanced chunkers

- `semantic` uses embeddings to decide when nearby sentences should stay together.
- `agentic_dynamic` can use Ollama if available. If Ollama is not available, it falls back to a heuristic implementation and explains that behavior.
- `modality_specific` shows how chunking changes when text contains headings, lists, and code blocks.

## Educational design principles used here

- Every major module contains comments explaining intent, not only mechanics.
- Each chunker implements the same interface so the differences are easy to study.
- The CLI is intentionally explicit so learners can trace each stage.

Start with the docs, then run the CLI. The project is built to be read as much as it is built to be executed.
