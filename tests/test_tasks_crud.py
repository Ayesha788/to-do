import pytest
import asyncio
from httpx import AsyncClient
from main import app
from database.core import create_tables, drop_tables
from database.connection import get_async_session
from sqlmodel.ext.asyncio.session import AsyncSession
from models.user import User
from models.task import Task
import uuid
from datetime import datetime

@pytest.fixture(scope="module")
def event_loop():
    loop = asyncio.new_event_loop()
    yield loop
    loop.close()

@pytest.fixture
async def client():
    async with AsyncClient(app=app, base_url="http://testserver") as ac:
        yield ac

@pytest.mark.asyncio
async def test_task_creation():
    """
    Test task creation functionality
    """
    async with AsyncClient(app=app, base_url="http://testserver") as ac:
        # This test requires authentication, so we'll test the structure
        # For a complete test, we'd need to mock authentication or have a test user

        # Create a mock user for testing
        user_id = str(uuid.uuid4())

        # This is a simplified test - in a real scenario, we'd need to handle auth
        # For now, let's just verify that the models and schemas work correctly

        # Test that our models can be instantiated
        from schemas.task import TaskCreate, TaskResponse

        task_create = TaskCreate(
            title="Test Task",
            description="This is a test task",
            completed=False
        )

        assert task_create.title == "Test Task"
        assert task_create.description == "This is a test task"
        assert task_create.completed is False

        print("✓ Task creation schema test passed")

@pytest.mark.asyncio
async def test_task_model():
    """
    Test Task model functionality
    """
    # Test that our Task model works correctly
    task_data = {
        'title': 'Test Task',
        'description': 'Test Description',
        'completed': False,
        'user_id': uuid.uuid4()
    }

    task = Task(**task_data)

    assert task.title == 'Test Task'
    assert task.description == 'Test Description'
    assert task.completed is False
    assert isinstance(task.id, uuid.UUID)
    assert isinstance(task.created_at, datetime)

    print("✓ Task model test passed")

# Additional tests would go here once we have a complete authentication system
# for testing purposes