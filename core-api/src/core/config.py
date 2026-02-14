import os
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """
    Configurações globais da aplicação.

    Gerencia variáveis de ambiente para serviços externos (LLM, Banco de Dados, Vetores)
    e configurações internas do modelo.
    """

    OLLAMA_BASE_URL: str = os.getenv("OLLAMA_BASE_URL", "http://ollama:11434")
    QDRANT_URL: str = os.getenv("QDRANT_URL", "http://qdrant:6333")
    DATABASE_URL: str = os.getenv(
        "DATABASE_URL", "postgresql://postgres:postgres@localhost:5432/local_ai"
    )

    COLLECTION_NAME: str = "local_docs"
    MEMORY_COLLECTION_NAME: str = "long_term_memory"

    GENERAL_MODEL: str = "llama3:8b"
    CODER_MODEL: str = "deepseek-coder-v2:16b"
    EMBEDDING_MODEL: str = "nomic-embed-text"


settings = Settings()
