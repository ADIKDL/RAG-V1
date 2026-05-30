from __future__ import annotations

from pathlib import Path

from app.models import Document


def load_documents(data_dir: str = "data") -> list[Document]:
    """Load markdown and text documents from the data directory."""

    root = Path(data_dir)
    documents: list[Document] = []
    for path in sorted(root.glob("*")):
        if path.suffix.lower() not in {".md", ".txt"}:
            continue
        documents.append(
            Document(
                doc_id=path.stem,
                title=path.stem.replace("_", " ").title(),
                text=path.read_text(encoding="utf-8"),
                metadata={"source_path": str(path)},
            )
        )
    return documents
