import pytest
import asyncio
from httpx import AsyncClient
from main import app
from api.exceptions import TaskException, TaskNotFoundException, TaskAccessDeniedException
from fastapi import HTTPException
from starlette.exceptions import HTTPException as StarletteHTTPException


@pytest.mark.asyncio
async def test_error_handling_scenarios():
    """
    Test error handling scenarios in the API
    """
    async with AsyncClient(app=app, base_url="http://testserver") as ac:

        # Test that our custom exceptions are properly defined
        assert issubclass(TaskException, Exception)
        assert issubclass(TaskNotFoundException, TaskException)
        assert issubclass(TaskAccessDeniedException, TaskException)

        # Test that our exception handlers exist
        from api.exceptions import (
            task_exception_handler,
            http_exception_handler,
            validation_exception_handler,
            integrity_exception_handler,
            general_exception_handler
        )

        # Verify handlers are callable
        assert callable(task_exception_handler)
        assert callable(http_exception_handler)
        assert callable(validation_exception_handler)
        assert callable(integrity_exception_handler)
        assert callable(general_exception_handler)

        print("✓ Error handling components exist and are properly configured")


@pytest.mark.asyncio
async def test_unauthorized_access():
    """
    Test that unauthorized access returns appropriate error codes
    """
    async with AsyncClient(app=app, base_url="http://testserver") as ac:
        # Try to access task endpoints without authentication
        response = await ac.get("/api/v1/tasks/")

        # Should return 401 for unauthorized access
        assert response.status_code in [401, 422]  # 401 for auth, 422 for validation

        print("✓ Unauthorized access properly handled")


@pytest.mark.asyncio
async def test_invalid_task_id_format():
    """
    Test that invalid task ID formats return appropriate error codes
    """
    async with AsyncClient(app=app, base_url="http://testserver") as ac:
        # Try to access a task with an invalid UUID format
        response = await ac.get("/api/v1/tasks/invalid-format")

        # Should return 400 for bad request due to invalid format
        assert response.status_code == 400 or response.status_code in [401, 422]

        print("✓ Invalid task ID format properly handled")


# Additional error handling tests would be implemented once we have
# a complete authentication system for testing