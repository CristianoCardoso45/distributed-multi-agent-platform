import sys
import os
from qdrant_client import QdrantClient
from qdrant_client.http import models as rest_models

# Adiciona o diretório src ao path
sys.path.append("/app")

from src.application.services.memory_service import MemoryService
from src.core.config import settings


def debug_user_1():
    print("--- Debugging User ID 1 ---")

    # 1. Test Relevance Logic
    service = MemoryService()
    test_phrase = "eu gosto muito de surfar, embora eu seja muito ruim"
    is_rel = service.is_relevant(test_phrase)
    print(f"Phrase: '{test_phrase}'")
    print(f"Is Relevant? {is_rel}")

    if not is_rel:
        print("  -> Failed because 'gosto muito de' does not match 'gosto de'?")

    # 2. Check Qdrant Content
    client = QdrantClient(url=settings.QDRANT_URL)
    collection_name = settings.MEMORY_COLLECTION_NAME

    search_filter = rest_models.Filter(
        must=[
            rest_models.FieldCondition(
                key="metadata.user_id",
                match=rest_models.MatchValue(value="1"),
            )
        ]
    )

    try:
        points = client.scroll(
            collection_name=collection_name, scroll_filter=search_filter, limit=10
        )[0]

        print(f"\n--- Saved Memories for User 1 ({len(points)}) ---")
        for p in points:
            print(
                f"- {p.payload.get('page_content', 'No content')} (Type: {p.payload.get('metadata', {}).get('type')})"
            )

    except Exception as e:
        print(f"Error reading Qdrant: {e}")


if __name__ == "__main__":
    debug_user_1()
