"""
Test data for verifying user data isolation
"""

from models.user import UserCreate
from auth.password_validation import is_password_strong
from passlib.context import CryptContext
import uuid

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(password: str) -> str:
    """Hash a password using bcrypt"""
    return pwd_context.hash(password)

# Sample test users
TEST_USERS = [
    {
        "id": str(uuid.uuid4()),
        "email": "user1@example.com",
        "first_name": "John",
        "last_name": "Doe",
        "hashed_password": hash_password("SecP123!"),
        "is_active": True,
        "is_verified": True
    },
    {
        "id": str(uuid.uuid4()),
        "email": "user2@example.com",
        "first_name": "Jane",
        "last_name": "Smith",
        "hashed_password": hash_password("AnP456@"),
        "is_active": True,
        "is_verified": True
    },
    {
        "id": str(uuid.uuid4()),
        "email": "user3@example.com",
        "first_name": "Bob",
        "last_name": "Johnson",
        "hashed_password": hash_password("ThP789#"),
        "is_active": True,
        "is_verified": True
    }
]

# Sample test data for different users (e.g., todo items)
TEST_USER_DATA = [
    # User 1's data
    {
        "id": str(uuid.uuid4()),
        "user_id": TEST_USERS[0]["id"],
        "title": "User 1's Task",
        "description": "This belongs to user 1",
        "completed": False
    },
    {
        "id": str(uuid.uuid4()),
        "user_id": TEST_USERS[0]["id"],
        "title": "User 1's Second Task",
        "description": "This also belongs to user 1",
        "completed": True
    },
    # User 2's data
    {
        "id": str(uuid.uuid4()),
        "user_id": TEST_USERS[1]["id"],
        "title": "User 2's Task",
        "description": "This belongs to user 2",
        "completed": False
    },
    {
        "id": str(uuid.uuid4()),
        "user_id": TEST_USERS[1]["id"],
        "title": "User 2's Second Task",
        "description": "This also belongs to user 2",
        "completed": True
    },
    # User 3's data
    {
        "id": str(uuid.uuid4()),
        "user_id": TEST_USERS[2]["id"],
        "title": "User 3's Task",
        "description": "This belongs to user 3",
        "completed": False
    }
]

def get_user_by_email(email: str):
    """Helper function to get user by email from test data"""
    for user in TEST_USERS:
        if user["email"] == email:
            return user
    return None

def get_user_data(user_id: str):
    """Get all data associated with a specific user"""
    user_data = []
    for data_item in TEST_USER_DATA:
        if data_item["user_id"] == user_id:
            user_data.append(data_item)
    return user_data

def get_other_users_data(user_id: str):
    """Get data that does not belong to the specified user"""
    other_data = []
    for data_item in TEST_USER_DATA:
        if data_item["user_id"] != user_id:
            other_data.append(data_item)
    return other_data