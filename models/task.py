from sqlmodel import SQLModel, Field
from typing import Optional
import uuid
from datetime import datetime

class TaskBase(SQLModel):
    title: str = Field(sa_column_kwargs={"max_length": 255})
    description: Optional[str] = Field(sa_column_kwargs={"nullable": True, "max_length": 1000}, default=None)
    completed: bool = Field(default=False)

class Task(TaskBase, table=True):
    """
    Task model for the task management system.
    Each task is associated with a specific user.
    """
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    user_id: uuid.UUID = Field(foreign_key="user.id")
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

class TaskCreate(TaskBase):
    """Schema for creating a new task"""
    pass

class TaskRead(TaskBase):
    """Schema for reading a task with its metadata"""
    id: uuid.UUID
    user_id: uuid.UUID
    created_at: datetime
    updated_at: datetime

class TaskUpdate(SQLModel):
    """Schema for updating an existing task"""
    title: Optional[str] = None
    description: Optional[str] = None
    completed: Optional[bool] = None