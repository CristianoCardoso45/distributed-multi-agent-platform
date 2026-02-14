import time
from uuid_utils import uuid7
from sqlalchemy import inspect
from sqlalchemy.exc import OperationalError
from sqlalchemy.orm import Session
from src.infrastructure.database.session import engine, SessionLocal
from src.domain.models.user import User, Base


def init_db(max_retries: int = 10, retry_interval: int = 3) -> None:
    """
    Inicializa o banco de dados, cria tabelas e insere dados iniciais (seed).

    Implementa política de retry para aguardar o banco estar pronto.

    Args:
        max_retries (int): Número máximo de tentativas de conexão.
        retry_interval (int): Intervalo em segundos entre tentativas.

    Raises:
        OperationalError: Se não for possível conectar após todas as tentativas.
    """
    print("Starting database initialization...")

    connected = False
    for attempt in range(max_retries):
        try:
            print(f"Connecting to database (Attempt {attempt + 1}/{max_retries})...")
            with engine.connect() as connection:
                pass
            print("Database connection successful.")
            connected = True
            break
        except OperationalError as e:
            if attempt < max_retries - 1:
                print(f"Database not ready. Retrying in {retry_interval}s...")
                time.sleep(retry_interval)
            else:
                print(f"Could not connect to database after several attempts: {e}")
                raise

    if not connected:
        return

    print("Creating tables...")
    Base.metadata.create_all(bind=engine)

    _seed_default_user()


def _seed_default_user() -> None:
    """Insere o usuário padrão se não existir."""
    from uuid import UUID

    db = SessionLocal()
    try:
        # Gera UUID v7 e converte para tipo padrão
        default_user_id = UUID(str(uuid7()))

        existing_user = (
            db.query(User).filter(User.email == "cristianocardoso45@gmail.com").first()
        )
        if not existing_user:
            print(f"Creating default user Cristiano with UUID: {default_user_id}...")
            user = User(
                id=default_user_id,
                name="Cristiano",
                email="cristianocardoso45@gmail.com",
            )
            db.add(user)
            db.commit()
            print(f"Default user created with ID: {default_user_id}")
        else:
            print(f"Default user already exists with ID: {existing_user.id}")
    except Exception as e:
        print(f"Error initializing database: {e}")
    finally:
        db.close()
