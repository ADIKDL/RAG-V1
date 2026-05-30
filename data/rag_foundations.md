# What Is Retrieval-Augmented Generation?

Retrieval-Augmented Generation, usually called RAG, combines information retrieval with language generation. A user asks a question, the system retrieves relevant document chunks, and the language model answers using that retrieved evidence.

## Why RAG Exists

Large language models are good at generating fluent text, but they do not always have the latest or most reliable facts available inside their weights. RAG reduces hallucinations by adding external knowledge at query time.

## Core Pipeline

The basic pipeline has several stages. First, documents are collected and cleaned. Next, the documents are split into chunks. Then each chunk is converted into an embedding vector. The vectors are stored in a vector database. When the user asks a question, the question is also embedded, and the system searches for the nearest chunks.

## Why Chunking Matters

Chunking matters because the retrieval system does not search raw documents directly. It searches chunk embeddings. If chunks are too small, they may lose context. If chunks are too large, they may mix unrelated ideas and reduce retrieval precision. Overlap can help preserve continuity across boundaries.

## Example Tradeoff

Fixed-size chunking is simple and fast, but it can cut through sentence or section boundaries. Semantic chunking is often more meaningful, but it is more expensive because it needs extra analysis to decide where topic shifts happen.

## Retrieval Quality

High retrieval quality usually depends on several decisions working together: chunk size, overlap, embedding model, metadata design, and the final prompt. Even a strong language model cannot compensate for weak retrieval if the wrong chunks are supplied.
