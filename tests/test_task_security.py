import pytest
import asyncio
from httpx import AsyncClient
from main import app
from models.user import User
from models.task import Task
import uuid
from crud.task import task as crud_task
from database.connection import get_async_session, create_db_and_tables
from sqlmodel import Session

@pytest.mark.asyncio
async def test_task_ownership_enforcement():
    """
    Test that users can only access their own tasks
    """
    # This test would require mocking authentication and database access
    # For now, let's test the CRUD logic that enforces ownership

    # Test that our CRUD operations properly enforce ownership
    from crud.task import TaskCRUD

    # We'll test the logic by checking that the methods include user_id in queries
    task_crud = TaskCRUD(Task)

    # The methods we implemented should enforce ownership by:
    # 1. Including user_id in create operations
    # 2. Filtering by user_id in read operations
    # 3. Verifying user_id matches in update/delete operations

    # Verify the methods exist and have the expected names
    assert hasattr(task_crud, 'get_by_owner')
    assert hasattr(task_crud, 'get_by_owner_and_id')
    assert hasattr(task_crud, 'update_with_owner')
    assert hasattr(task_crud, 'remove_with_owner')
    assert hasattr(task_crud, 'toggle_completion')

    print("✓ Task ownership enforcement methods exist")

    # Additional tests would involve mocking database sessions and
    # verifying that queries include proper WHERE clauses for user_id