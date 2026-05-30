# What Is RAG?

RAG stands for Retrieval-Augmented Generation.

The idea is simple:

1. Store useful knowledge outside the language model.
2. Retrieve the most relevant knowledge when a question arrives.
3. Ask the language model to answer using that retrieved evidence.

This design is powerful because it separates **knowledge storage** from **language generation**.

## Why not just ask the LLM directly?

An LLM can answer from its training data, but:

- it may not know your private documents
- it may not know recent changes
- it may hallucinate details
- it cannot cite what it never retrieved

RAG helps by grounding the answer in retrieved context.

## Main stages

- document loading
- chunking
- embedding
- vector storage
- retrieval
- generation

Each stage matters. This project is designed so you can inspect every one of them.
