# Content Forms Inside Documents

Some documents contain more than simple prose. They may include lists, code, step-by-step procedures, and explanations mixed together.

## List Example

- Retrieval adds external knowledge.
- Chunking shapes what retrieval can see.
- Embeddings convert text into vectors.
- The vector database stores and searches those vectors.

## Code Example

```python
def retrieve(question_embedding, database, top_k=4):
    return database.similarity_search(question_embedding, top_k=top_k)
```

## Why Modality Matters

Code blocks often benefit from preserving line grouping. Lists often benefit from staying together because their meaning is distributed across multiple bullet points. Explanatory paragraphs are usually best chunked by sentence or section boundaries.
