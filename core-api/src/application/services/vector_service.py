from src.infrastructure.vector_store.qdrant_client import QdrantClientFactory


class VectorService:
    """
    Serviço de aplicação para gerenciar operações no banco de vetores.
    """

    def __init__(self):
        self.vector_store = QdrantClientFactory.get_vector_store()

    def index_text(self, text: str):
        """Indexa um texto no banco de vetores."""
        self.vector_store.add_texts([text])

    def search_similar(self, query: str, limit: int = 3):
        """
        Busca documentos similares.
        Args:
            query (str): A busca do usuário.
            limit (int): Número de resultados.
        Returns:
            list: Lista de conteúdos encontrados.
        """
        results = self.vector_store.similarity_search(query, k=limit)
        return [doc.page_content for doc in results]
