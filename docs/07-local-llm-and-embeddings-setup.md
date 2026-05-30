# Local LLM and Embeddings Setup

## Embeddings

This project uses `sentence-transformers/all-MiniLM-L6-v2` by default.

Why this choice:

- small and practical
- good enough for a teaching project
- works locally
- outputs 384-dimensional vectors, which match the database schema

## Ollama

Install Ollama if you want local generation.

Example:

```bash
ollama pull llama3.1:8b
```

If Ollama is not installed, ingestion and retrieval still work.
