import datetime
from typing import List, Optional
from langchain_core.documents import Document
from src.infrastructure.vector_store.qdrant_client import QdrantClientFactory
from src.core.config import settings


class MemoryService:
    """
    Serviço responsável por gerenciar a memória de longo prazo no Qdrant.
    """

    def __init__(self):
        self.vector_store = QdrantClientFactory.get_vector_store(
            collection_name=settings.MEMORY_COLLECTION_NAME
        )

    def is_relevant(self, text: str) -> bool:
        """
        Filtro de relevância para decidir se uma informação merece ser memorizada.

        Verifica palavras-chave simples e compostas, além do tamanho do texto,
        para ignorar saudações curtas ou frases sem conteúdo semântico rico.

        Args:
            text (str): O texto a ser avaliado.

        Returns:
            bool: True se o texto conter informações relevantes (fatos, preferências, projetos).
        """
        # Palavras-chave simples
        simple_keywords = [
            "projeto",
            "decidimos",
            "arquitetura",
            "tecnologia",
            "objetivo",
            "contexto",
            "importante",
            "lição",
            "erro",
            "aniversário",
            "estudo",
        ]

        # Frases compostas que exigem match exato ou parcial inteligente
        compound_keywords = [
            "meu nome",
            "me chamo",
            "sou o",
            "sou a",
            "sou um",
            "sou uma",
            "prefiro",
            "gosto de",
            "gosto muito",
            "trabalho com",
            "odeio",
            "amo",
            "nasci em",
            "moro em",
        ]

        text_lower = text.lower()

        # 1. Checa palavras simples
        if any(k in text_lower for k in simple_keywords):
            return True

        # 2. Checa frases compostas com flexibilidade (ex: "gosto" e "de" próximos)
        # Por enquanto, vamos simplificar adicionando variações comuns
        extended_keywords = compound_keywords + ["gosto muito de", "não gosto de"]

        return any(key in text_lower for key in extended_keywords) or len(text) > 50

    def save_memory(self, text: str, user_id: str, category: str = "fact"):
        """
        Salva uma nova memória no Qdrant.
        Args:
            text (str): O conteúdo da memória.
            user_id (str): ID do usuário associado.
            category (str): Categoria da memória (fact, preference, context).
        """
        if not self.is_relevant(text):
            return

        metadata = {
            "user_id": user_id,
            "timestamp": datetime.datetime.now().isoformat(),
            "type": category,
        }

        doc = Document(page_content=text, metadata=metadata)
        try:
            self.vector_store.add_documents([doc])
        except Exception:
            # Silently fail in case of error to not break the chat flow
            pass

    def get_relevant_memories(
        self, query: str, user_id: str, limit: int = 5
    ) -> List[str]:
        """
        Busca memórias relevantes para o contexto atual do usuário.
        Args:
            query (str): A consulta atual.
            user_id (str): ID do usuário para filtrar.
            limit (int): Máximo de memórias a retornar.
        Returns:
            List[str]: Lista de conteúdos de memórias encontradas.
        """
        from qdrant_client.http import models as rest_models

        # Filtro por user_id nos metadados usando a sintaxe correta do Qdrant
        search_filter = rest_models.Filter(
            must=[
                rest_models.FieldCondition(
                    key="metadata.user_id",
                    match=rest_models.MatchValue(value=user_id),
                )
            ]
        )

        try:
            # Busca com score (similaridade de cosseno)
            results_with_score = self.vector_store.similarity_search_with_score(
                query, k=limit, filter=search_filter
            )

            # Filtra resultados com score baixo (ex: < 0.70)
            # Obs: Cosine similarity vai de -1 a 1.
            # Valores acima de 0.7 geralmente indicam boa relevância semântica.
            threshold = 0.55  # Começando conservador, mas filtrando ruído total
            relevant_memories = []

            for doc, score in results_with_score:
                if score >= threshold:
                    relevant_memories.append(
                        f"{doc.page_content} (Relevância: {score:.2f})"
                    )

            return relevant_memories
        except Exception as e:
            print(f"Error fetching memories: {e}")
            return []
