from sqlalchemy import Column, String, DateTime
from sqlalchemy.dialects.postgresql import UUID as PGUUID
from sqlalchemy.sql import func
from uuid import UUID
from uuid_utils import uuid7
from src.infrastructure.database.session import Base


def generate_uuid7():
    """Gera UUID v7 e converte para tipo UUID padrão."""
    return UUID(str(uuid7()))


class User(Base):
    """
    Modelo de dados representando um usuário do sistema.

    Attributes:
        id (UUID): Identificador único global do usuário (UUID v7).
        name (str): Nome do usuário.
        email (str): Endereço de email do usuário.
        created_at (datetime): Data e hora de criação do registro.
    """

    __tablename__ = "users"

    id = Column(
        PGUUID(as_uuid=True), primary_key=True, default=generate_uuid7, index=True
    )
    name = Column(String, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
