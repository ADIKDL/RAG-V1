from __future__ import annotations

from dataclasses import dataclass
from os import getenv

from dotenv import load_dotenv


load_dotenv()


@dataclass(slots=True)
class Settings:
    """Central configuration for the learning project.

    Keeping settings in one place helps readers understand which parts of a RAG
    pipeline are environment-driven and which are hard-coded application logic.
    """

    postgres_host: str = getenv("POSTGRES_HOST", "localhost")
    postgres_port: int = int(getenv("POSTGRES_PORT", "5432"))
    postgres_db: str = getenv("POSTGRES_DB", "rag_lab")
    postgres_user: str = getenv("POSTGRES_USER", "rag_user")
    postgres_password: str = getenv("POSTGRES_PASSWORD", "rag_password")
    embedding_model: str = getenv(
        "EMBEDDING_MODEL", "sentence-transformers/all-MiniLM-L6-v2"
    )
    ollama_base_url: str = getenv("OLLAMA_BASE_URL", "http://localhost:11434")
    ollama_model: str = getenv("OLLAMA_MODEL", "llama3.1:8b")
    default_top_k: int = int(getenv("DEFAULT_TOP_K", "4"))

    @property
    def postgres_dsn(self) -> str:
        return (
            f"host={self.postgres_host} port={self.postgres_port} "
            f"dbname={self.postgres_db} user={self.postgres_user} "
            f"password={self.postgres_password}"
        )


settings = Settings()
