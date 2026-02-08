from sqlalchemy.ext.asyncio import AsyncEngine
from .session import async_engine
from models.user import User
from models.task import Task
from sqlmodel import SQLModel
import os
from dotenv import load_dotenv

load_dotenv()

def get_db_engine() -> AsyncEngine:
    """
    Returns the configured database engine
    """
    return async_engine

async def create_tables():
    """
    Creates all tables in the database
    This function should be called when starting the application
    """
    async with async_engine.begin() as conn:
        await conn.run_sync(SQLModel.metadata.create_all)

async def drop_tables():
    """
    Drops all tables in the database
    WARNING: This will delete all data!
    """
    async with async_engine.begin() as conn:
        await conn.run_sync(SQLModel.metadata.drop_all)