from fastapi import FastAPI
from src.presentation.api.v1.endpoints import router as api_router

app = FastAPI(
    title="Local AI Platform - Clean Architecture",
    description="Sistema profissional de roteamento de LLM e Vector Store",
    version="1.0.0",
)


@app.on_event("startup")
def on_startup() -> None:
    """
    Hook de inicialização da aplicação.

    Garante que o banco de dados esteja pronto e com as tabelas criadas
    antes de aceitar requisições.
    """
    from src.infrastructure.database.init_db import init_db

    init_db()


# Inclui as rotas da API
app.include_router(api_router, tags=["AI Capabilities"])


@app.get("/health", tags=["System"])
async def health_check() -> dict:
    """
    Endpoint de verificação de saúde (Health Check).

    Utilizado por orquestradores (Docker/K8s) para saber se a API está online.
    """
    return {"status": "healthy"}
