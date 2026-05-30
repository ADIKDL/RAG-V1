# RAG Pipeline Walkthrough

This project follows a classic RAG pipeline.

## 1. Load documents

Files from `data/` are loaded into `Document` objects.

## 2. Chunk documents

Each strategy implements the same interface: `chunk(document) -> list[Chunk]`.

That is deliberate. It makes the chunkers easy to compare.

## 3. Embed chunks

The embedding model converts each chunk into a 384-dimensional vector.

## 4. Store in PostgreSQL

The chunk text, metadata, and embedding are written to `rag_chunks`.

## 5. Retrieve relevant chunks

At question time, the query is embedded and the nearest chunks are selected.

## 6. Generate an answer

If Ollama is available, the project asks the local LLM to answer using the retrieved context.

If Ollama is not available, the project still works as a retrieval study tool and returns a clear fallback message.
