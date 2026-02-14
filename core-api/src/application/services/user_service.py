from typing import Optional
from uuid import UUID
from sqlalchemy.orm import Session
from src.domain.models.user import User


class UserService:
    """
    Serviço de domínio para operações relacionadas a usuários.
    """

    def __init__(self, db: Session):
        self.db = db

    def get_user_by_id(self, user_id: str) -> Optional[User]:
        """
        Busca um usuário pelo seu ID UUID.

        Args:
            user_id (str): O UUID do usuário como string.

        Returns:
            User: O objeto usuário se encontrado, None caso contrário.
        """
        try:
            uuid_obj = UUID(user_id)
            return self.db.query(User).filter(User.id == uuid_obj).first()
        except (ValueError, AttributeError):
            return None

    def get_user_by_email(self, email: str) -> Optional[User]:
        """
        Busca um usuário pelo endereço de email.

        Args:
            email (str): O email do usuário.

        Returns:
            User: O objeto usuário se encontrado, None caso contrário.
        """
        return self.db.query(User).filter(User.email == email).first()
