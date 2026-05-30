# How To Extend The Project

Once you understand the baseline, try these extensions:

- add reranking after vector search
- add hybrid retrieval with keyword plus vector search
- track chunk statistics in a separate table
- add evaluation metrics such as hit rate or answer faithfulness
- add a notebook that visualizes chunk boundaries
- add another vector store to compare with PostgreSQL

## Good engineering habits to practice

- keep chunkers behind a shared interface
- separate model wrappers from business logic
- store metadata alongside embeddings
- make advanced features optional instead of mandatory
