from sqlmodel import create_engine
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
import os
from dotenv import load_dotenv

load_dotenv()

# Get database URL from environment
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./todo_app.db")

# Create engines based on the database type
if DATABASE_URL.startswith("postgresql://") or DATABASE_URL.startswith("postgres://"):
    # For PostgreSQL, use async engine
    if DATABASE_URL.startswith("postgresql://"):
        DATABASE_URL_ASYNC = DATABASE_URL.replace("postgresql://", "postgresql+asyncpg://", 1)
    else:
        DATABASE_URL_ASYNC = DATABASE_URL.replace("postgres://", "postgresql+asyncpg://", 1)

    async_engine = create_async_engine(DATABASE_URL_ASYNC)
else:
    # For SQLite, use aiosqlite for async operations
    DATABASE_URL_ASYNC = DATABASE_URL.replace("sqlite:///", "sqlite+aiosqlite:///", 1)
    async_engine = create_async_engine(
        DATABASE_URL_ASYNC,
        connect_args={"check_same_thread": False}
    )

# Create sync engine
if DATABASE_URL.startswith("postgresql://") or DATABASE_URL.startswith("postgres://"):
    sync_engine = create_engine(
        DATABASE_URL.replace("postgresql+asyncpg://", "postgresql://") if "postgresql+asyncpg://" in DATABASE_URL else DATABASE_URL
    )
else:
    sync_engine = create_engine(
        DATABASE_URL,
        connect_args={"check_same_thread": False}
    )

# Create async session maker
AsyncSessionLocal = async_sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=async_engine,
    class_=AsyncSession,
    expire_on_commit=False
)

async def get_async_session():
    """
    Dependency to get async DB session
    """
    async with AsyncSessionLocal() as session:
        yield session