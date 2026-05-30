# Chunking Strategy Notes

## Fixed-Size Chunking

Fixed-size chunking splits text into equal windows, often measured in words, characters, or tokens. It is easy to implement and easy to reason about, which makes it a good baseline for experiments.

## Sentence-Based Chunking

Sentence-based chunking keeps sentence boundaries intact. This usually improves readability and preserves local meaning better than blind windows.

## Recursive Chunking

Recursive chunking tries to preserve structure by splitting on large boundaries first, such as paragraphs, then smaller ones, such as sentences, and finally words when necessary. It is often a practical default for semi-structured documents.

## Semantic Chunking

Semantic chunking groups text according to meaning rather than only position. If neighboring sentences discuss the same idea, they stay together. If the topic changes sharply, a new chunk begins.

## Sliding Window Chunking

Sliding windows create overlap by moving a window over the text with a stride smaller than the window size. This improves recall when an important detail sits near a chunk boundary.

## Hierarchical Chunking

Hierarchical chunking uses document structure such as chapters, sections, and subsections. It can help the retriever preserve coarse-to-fine context, which is useful for long technical documents.

## Contextual Chunking

Contextual chunking stores a small unit of text along with surrounding information such as headings or adjacent text. The retriever benefits from extra context without always making the core chunk much larger.

## Modality-Specific Chunking

Not all content types should be chunked the same way. Lists, prose, tables, and code often need different boundaries. Modality-specific chunking acknowledges that structure.

## Agentic Chunking

Agentic chunking uses an LLM or reasoning system to decide chunk boundaries dynamically. It can adapt to the document, but it introduces more cost, complexity, and variability.
