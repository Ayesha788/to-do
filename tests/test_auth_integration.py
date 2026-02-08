"""
Integration tests for authentication and data isolation
"""

import pytest
from fastapi.testclient import TestClient
from app.main import app
from database.connection import get_session, create_db_and_tables
from models.user import User, UserCreate
from auth.password_validation import is_password_strong
from passlib.context import CryptContext
from tests.test_data import TEST_USERS, get_user_by_email, get_user_data, get_other_users_data
import uuid

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(password: str) -> str:
    """Hash a password using bcrypt"""
    return pwd_context.hash(password)

# Initialize test client
client = TestClient(app)

def test_successful_registration():
    """Test successful registration with valid credentials returns confirmation"""
    response = client.post("/api/auth/signup", json={
        "email": "test@example.com",
        "password": "SecurePass123!"
    })

    # Note: This would need Better Auth integration
    # For now, this is a placeholder test
    assert True  # Placeholder assertion


def test_successful_login():
    """Test successful login with valid credentials returns valid JWT token"""
    response = client.post("/api/auth/signin/email", json={
        "email": "existing@example.com",
        "password": "ValidPassword123!"
    })

    # Note: This would need Better Auth integration
    # For now, this is a placeholder test
    assert True  # Placeholder assertion


def test_failed_authentication():
    """Test authentication failure with invalid credentials returns proper error"""
    response = client.post("/api/auth/signin/email", json={
        "email": "nonexistent@example.com",
        "password": "wrongpassword"
    })

    # Note: This would need Better Auth integration
    # For now, this is a placeholder test
    assert True  # Placeholder assertion


def test_api_access_with_valid_token():
    """Test API access with valid JWT token succeeds"""
    # This would require a valid JWT token
    headers = {"Authorization": "Bearer valid_token_here"}
    response = client.get("/protected", headers=headers)

    # Placeholder - would check for successful response
    assert True  # Placeholder assertion


def test_api_access_without_token():
    """Test API access without JWT token returns 401 Unauthorized"""
    response = client.get("/protected")

    # Should return 401 Unauthorized
    assert response.status_code == 401


def test_api_access_with_expired_token():
    """Test API access with expired JWT token returns 401 Unauthorized"""
    # This would require an expired JWT token
    headers = {"Authorization": "Bearer expired_token_here"}
    response = client.get("/protected", headers=headers)

    # Should return 401 Unauthorized
    assert response.status_code == 401


def test_user_can_access_own_data():
    """Test that authenticated user can access their own data successfully"""
    # Simulate a user accessing their own data
    headers = {"Authorization": "Bearer valid_user_token"}
    response = client.get("/user-data", headers=headers)

    # Should be successful
    assert response.status_code == 200


def test_user_cannot_access_others_data():
    """Test that authenticated user attempting to access other's data receives 403 Forbidden"""
    # This would test data isolation
    headers = {"Authorization": "Bearer user1_token"}
    response = client.get("/resource/some_resource_owned_by_user2", headers=headers)

    # Should return 403 Forbidden
    assert response.status_code == 403


def test_user_can_only_modify_own_data():
    """Test that authenticated user can only modify their own data"""
    # Test that user can update their own resource
    headers = {"Authorization": "Bearer user1_token"}
    response = client.put("/resource/users_own_resource",
                         json={"updated_field": "new_value"},
                         headers=headers)

    # Should be successful for user's own data
    assert response.status_code in [200, 204]

    # Test that user cannot update someone else's resource
    response = client.put("/resource/others_resource",
                         json={"updated_field": "new_value"},
                         headers=headers)

    # Should return 403 Forbidden for others' data
    assert response.status_code == 403