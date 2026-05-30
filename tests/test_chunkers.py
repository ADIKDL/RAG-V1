from app.chunking.fixed_size import FixedSizeChunker
from app.chunking.hierarchical import HierarchicalChunker
from app.chunking.modality_specific import ModalitySpecificChunker
from app.chunking.sentence_based import SentenceBasedChunker
from app.models import Document


def test_fixed_size_chunker_creates_multiple_chunks() -> None:
    document = Document("doc1", "Doc 1", "word " * 300)
    chunks = FixedSizeChunker(chunk_size=50, overlap=10).chunk(document)
    assert len(chunks) >= 5
    assert all(chunk.strategy == "fixed_size" for chunk in chunks)


def test_sentence_chunker_preserves_sentence_grouping() -> None:
    text = "One sentence. Two sentence. Three sentence. Four sentence."
    document = Document("doc2", "Doc 2", text)
    chunks = SentenceBasedChunker(sentences_per_chunk=2).chunk(document)
    assert len(chunks) == 2
    assert "One sentence." in chunks[0].text


def test_hierarchical_chunker_uses_section_context() -> None:
    text = "# Intro\nThis is an introduction. " * 20
    document = Document("doc3", "Doc 3", text)
    chunks = HierarchicalChunker(child_chunk_size=20, child_overlap=5).chunk(document)
    assert chunks
    assert chunks[0].context_text is not None
    assert "Section:" in chunks[0].context_text


def test_modality_specific_chunker_detects_code_block() -> None:
    text = "Paragraph one.\n\n```python\nprint('hello')\n```"
    document = Document("doc4", "Doc 4", text)
    chunks = ModalitySpecificChunker().chunk(document)
    assert chunks
    assert any(chunk.metadata.get("block_type") == "code" for chunk in chunks)
