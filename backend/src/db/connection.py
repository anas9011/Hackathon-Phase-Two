from typing import Generator
from contextlib import asynccontextmanager
from sqlmodel import create_engine, Session, SQLModel
from src.config import settings

# --- NEON FIX START ---
connection_url = str(settings.database_url)

# Neon synchronous metadata creation ke liye psycopg driver zaroori hai
if "asyncpg" in connection_url:
    connection_url = connection_url.replace("asyncpg", "psycopg")

engine = create_engine(
    connection_url,
    echo=True,  # Isay True rakhein taake terminal mein tables bante nazar aayein
    connect_args={"sslmode": "require"}
)
# --- NEON FIX END ---

def get_db() -> Generator[Session, None, None]:
    """Dependency for FastAPI endpoints."""
    with Session(engine) as session:
        try:
            yield session
        finally:
            session.close()

@asynccontextmanager
async def get_db_async() -> Generator[Session, None, None]:
    """Async context manager for database sessions."""
    with Session(engine) as session:
        try:
            yield session
        finally:
            session.close()

def init_db() -> None:
    """Initialize database by creating all tables."""
    SQLModel.metadata.create_all(engine)