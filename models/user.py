from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime
import uuid

class UserBase(SQLModel):
    email: str = Field(sa_column_kwargs={"unique": True, "nullable": False, "max_length": 255})
    first_name: Optional[str] = Field(sa_column_kwargs={"nullable": True, "max_length": 100}, default=None)
    last_name: Optional[str] = Field(sa_column_kwargs={"nullable": True, "max_length": 100}, default=None)

class User(UserBase, table=True):
    """
    User model representing a registered user with email, authentication status, and associated data
    """
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    hashed_password: str = Field(nullable=False)
    is_active: bool = Field(default=True)
    is_verified: bool = Field(default=False)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

class UserCreate(UserBase):
    password: str

class UserRead(UserBase):
    id: uuid.UUID
    is_active: bool
    is_verified: bool
    created_at: datetime
    updated_at: datetime

class UserUpdate(SQLModel):
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    is_active: Optional[bool] = None