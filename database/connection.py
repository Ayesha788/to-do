from sqlmodel import create_engine, Session
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker, session
from typing import Generator, AsyncGenerator
import os
from dotenv import load_dotenv

load_dotenv()

# Database URL from environment variable
# Using SQLite for development/testing, PostgreSQL for production
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./todo_app.db")

# Determine the correct async engine based on database type
if DATABASE_URL.startswith("postgresql://") or DATABASE_URL.startswith("postgres://"):
    # For PostgreSQL, use asyncpg
    if DATABASE_URL.startswith("postgresql://"):
        DATABASE_URL_ASYNC = DATABASE_URL.replace("postgresql://", "postgresql+asyncpg://", 1)
    else:
        DATABASE_URL_ASYNC = DATABASE_URL.replace("postgres://", "postgresql+asyncpg://", 1)

    # Create async engine with connection pooling settings
    async_engine = create_async_engine(
        DATABASE_URL_ASYNC,
        pool_pre_ping=True,  # Verify connections before use
        pool_recycle=300,    # Recycle connections after 5 minutes
        echo=False           # Set to True for SQL query logging during development
    )
else:
    # For SQLite, use aiosqlite
    DATABASE_URL_ASYNC = DATABASE_URL.replace("sqlite:///", "sqlite+aiosqlite:///", 1)

    # Create async engine with connection pooling settings
    async_engine = create_async_engine(
        DATABASE_URL_ASYNC,
        # Enable foreign key constraints for SQLite
        connect_args={"check_same_thread": False},
        pool_pre_ping=True,  # Verify connections before use
        pool_recycle=300,    # Recycle connections after 5 minutes
        echo=False           # Set to True for SQL query logging during development
    )

# Create async session maker
AsyncSessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=async_engine,
    class_=AsyncSession,
    expire_on_commit=False
)

# Sync engine for compatibility
if DATABASE_URL.startswith("postgresql://") or DATABASE_URL.startswith("postgres://"):
    sync_engine = create_engine(
        DATABASE_URL.replace("postgresql+asyncpg://", "postgresql://") if "postgresql+asyncpg://" in DATABASE_URL else DATABASE_URL,
        pool_pre_ping=True,
        pool_recycle=300,
        echo=False
    )
else:
    sync_engine = create_engine(
        DATABASE_URL,
        connect_args={"check_same_thread": False},
        pool_pre_ping=True,
        pool_recycle=300,
        echo=False
    )

def get_session() -> Generator[Session, None, None]:
    """
    Dependency to provide synchronous database sessions
    """
    with Session(sync_engine) as session:
        yield session

async def get_async_session() -> AsyncGenerator[AsyncSession, None]:
    """
    Dependency to provide asynchronous database sessions
    """
    async with AsyncSessionLocal() as session:
        yield session

def create_db_and_tables():
    """
    Create database tables - call this on startup
    """
    from models.user import User
    from models.task import Task
    from sqlmodel import SQLModel

    SQLModel.metadata.create_all(sync_engine)