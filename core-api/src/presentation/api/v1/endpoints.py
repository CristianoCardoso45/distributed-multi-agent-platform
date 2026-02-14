from fastapi import APIRouter, Depends
from src.domain.schemas import ChatRequest, IndexRequest
from src.application.services.ai_service import AIService
from src.application.services.vector_service import VectorService

router = APIRouter()


@router.post("/chat", summary="Conversa inteligente com roteamento e memória")
async def chat(request: ChatRequest, service: AIService = Depends(AIService)) -> dict:
    """
    Endpoint principal de chat.

    Processa a mensagem do usuário, recupera contexto histórico e gera uma resposta
    usando o modelo LLM mais adequado.
    """
    return service.get_chat_response(request.message, user_id=request.user_id)


@router.post("/index", summary="Indexar novo conhecimento")
async def index(
    request: IndexRequest, service: VectorService = Depends(VectorService)
) -> dict:
    """
    Endpoint para ingestão manual de conhecimento.

    Permite adicionar documentos de texto diretamente à memória vetorial.
    """
    service.index_text(request.text)
    return {"status": "success", "message": "Documento indexado com sucesso"}


@router.post("/search", summary="Busca semântica no banco de vetores")
async def search(
    request: ChatRequest, service: VectorService = Depends(VectorService)
) -> dict:
    """
    Endpoint de depuração para busca vetorial.

    Retorna os documentos mais similares à query enviada, com seus scores.
    """
    results = service.search_similar(request.message)
    return {"results": results}
