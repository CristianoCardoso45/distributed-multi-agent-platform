from langchain_qdrant import QdrantVectorStore
from langchain_ollama import OllamaEmbeddings
from qdrant_client import QdrantClient
from src.core.config import settings


class QdrantClientFactory:
    """
    Factory para criar e gerenciar conexões com o Qdrant.
    """

    @staticmethod
    def get_embeddings() -> OllamaEmbeddings:
        """Retorna a instância de embeddings via Ollama."""
        return OllamaEmbeddings(
            model=settings.EMBEDDING_MODEL, base_url=settings.OLLAMA_BASE_URL
        )

    @classmethod
    def get_vector_store(cls, collection_name: str = None) -> QdrantVectorStore:
        """
        Retorna a instância do Qdrant Vector Store, garantindo que a coleção exista.

        Se a coleção não existir, ela será criada automaticamente com a configuração
        de dimensionalidade detectada dinamicamente via embedding de teste.

        Args:
            collection_name (str, optional): Nome da coleção. Se omitido, usa o padrão das configurações.

        Returns:
            QdrantVectorStore: Instância configurada do store vetorial.
        """
        col_name = collection_name or settings.COLLECTION_NAME
        client = QdrantClient(url=settings.QDRANT_URL)

        # Verifica se a coleção existe, se não, cria
        from qdrant_client.http import models as rest_models

        collections = client.get_collections().collections
        if not any(c.name == col_name for c in collections):
            embeddings = cls.get_embeddings()
            # Detecta a dimensão fazendo um embedding de teste
            sample_vector = embeddings.embed_query("test")
            dim = len(sample_vector)

            client.create_collection(
                collection_name=col_name,
                vectors_config=rest_models.VectorParams(
                    size=dim, distance=rest_models.Distance.COSINE
                ),
            )

        return QdrantVectorStore(
            client=client,
            collection_name=col_name,
            embedding=cls.get_embeddings(),
        )
