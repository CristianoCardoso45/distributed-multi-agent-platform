from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    """
    Modelo de transferência de dados (DTO) para requisições de chat.

    Attributes:
        message (str): A mensagem enviada pelo usuário.
        user_id (str): ID do usuário para contexto e memória.
    """

    message: str = Field(..., description="A mensagem ou consulta do usuário")
    user_id: str = Field(
        default="default_user", description="Identificador único do usuário"
    )


class IndexRequest(BaseModel):
    """
    Modelo de transferência de dados (DTO) para indexação de documentos.

    Attributes:
        text (str): Conteúdo textual a ser vetorizado e armazenado.
    """

    text: str = Field(..., description="O conteúdo de texto a ser indexado")
