# Chunking Strategy Comparison

Use this project to compare chunkers across the same source documents and questions.

## Suggested comparison criteria

- number of chunks produced
- average chunk size
- boundary quality
- retrieval relevance
- amount of overlap
- cost and complexity

## Quick intuition

- `fixed_size`: best baseline, weakest structure awareness
- `sentence_based`: simple and readable
- `recursive`: strong practical default for structured prose
- `semantic`: more meaning-aware, more compute-heavy
- `sliding_window`: better recall near boundaries
- `hierarchical`: useful for long structured documents
- `contextual`: adds richer retrieval context
- `topic_basic`: easy topic boundary teaching example
- `modality_specific`: useful when docs mix prose and code
- `agentic_dynamic`: most adaptive, highest complexity
