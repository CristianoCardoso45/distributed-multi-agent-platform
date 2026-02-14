import sys
import os
from qdrant_client import QdrantClient

# Adiciona o diretório src ao path
sys.path.append("/app")

from src.application.services.memory_service import MemoryService
from src.core.config import settings


def diagnostic():
    client = QdrantClient(url=settings.QDRANT_URL)
    collection_name = settings.MEMORY_COLLECTION_NAME

    print(f"--- Qdrant Collection: {collection_name} ---")
    try:
        points = client.scroll(collection_name=collection_name, limit=10)[0]
        print(f"Found {len(points)} points in collection.")
        for p in points:
            print(f"ID: {p.id}")
            print(f"Payload: {p.payload}")
    except Exception as e:
        print(f"Error scrolling collection: {e}")

    print("\n--- Testing MemoryService Retrieval ---")
    service = MemoryService()
    user_id = "default_user"
    query = "meu nome"

    memories = service.get_relevant_memories(query, user_id)
    print(f"Query: '{query}' for user '{user_id}'")
    print(f"Retrieved memories ({len(memories)}):")
    for m in memories:
        print(f"- {m}")

    query2 = "você sabe meu nome?"
    memories2 = service.get_relevant_memories(query2, user_id)
    print(f"\nQuery: '{query2}' for user '{user_id}'")
    print(f"Retrieved memories ({len(memories2)}):")
    for m in memories2:
        print(f"- {m}")


if __name__ == "__main__":
    diagnostic()
