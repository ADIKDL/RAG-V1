# PostgreSQL and pgvector

`pgvector` is a PostgreSQL extension that adds a vector data type and vector similarity operations.

In this project, each stored row contains:

- `chunk_id`
- `doc_id`
- `strategy`
- `text`
- `context_text`
- `metadata`
- `embedding`

## Why keep metadata?

Metadata is critical in real RAG systems. It lets you:

- filter by source or tenant
- inspect chunk origin
- compare chunking strategies
- reconstruct context later

## Similarity search used here

We use cosine distance through `embedding <=> query_embedding`.

Smaller distance means the chunk is more similar to the question.
