# How Vector Databases Work

Embeddings convert text into numeric vectors. Similar meanings tend to produce vectors that point in similar directions.

That lets us search by meaning instead of exact keyword match.

## Basic flow

1. Convert each chunk into an embedding vector.
2. Store the vector with the original chunk text and metadata.
3. Embed the user question.
4. Search for the nearest stored vectors.

## Why PostgreSQL plus pgvector?

This project uses PostgreSQL with `pgvector` because it shows that a familiar relational database can also act as a practical vector store.

That makes it easier to teach:

- structured metadata
- SQL filtering
- similarity search
- production-friendly storage patterns
