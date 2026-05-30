# Chunking Fundamentals

Chunking is one of the most important design choices in a RAG system.

## Why chunk at all?

Documents are often too large to embed and retrieve as single units. Chunking creates smaller retrieval units.

## What makes a good chunk?

A good chunk is usually:

- small enough to be specific
- large enough to preserve meaning
- aligned with natural boundaries when possible
- supported by useful metadata

## Common tradeoffs

- smaller chunks can improve precision but may lose context
- larger chunks preserve context but may reduce retrieval focus
- overlap can improve recall but increases storage and duplication
- semantic methods can improve coherence but cost more to compute

This project lets you observe those tradeoffs directly.
