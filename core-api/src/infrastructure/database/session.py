from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from src.core.config import settings

engine = create_engine(settings.DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


from typing import Generator
from sqlalchemy.orm import Session as SQLAlchemySession

# ... imports ...


def get_db() -> Generator[SQLAlchemySession, None, None]:
    """
    Gerador de sessão do banco de dados para injeção de dependência.

    Yields:
        Session: Uma sessão SQLAlchemy ativa.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
