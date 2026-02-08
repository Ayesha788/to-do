from typing import List, Optional
from sqlmodel import select
from sqlmodel.ext.asyncio.session import AsyncSession
from sqlalchemy.exc import IntegrityError
from .base import CRUDBase
from models.task import Task, TaskCreate, TaskUpdate
from models.user import User
import uuid

class TaskCRUD(CRUDBase[Task, TaskCreate, TaskUpdate]):
    """
    CRUD operations for Task model with user ownership enforcement.
    """

    async def create_with_owner(
        self, db: AsyncSession, *, obj_in: TaskCreate, owner_id: uuid.UUID
    ) -> Task:
        """
        Create a task associated with a specific owner
        """
        task_dict = obj_in.dict()
        db_obj = Task(**task_dict, user_id=owner_id)
        db.add(db_obj)
        await db.commit()
        await db.refresh(db_obj)
        return db_obj

    async def get_by_owner(
        self, db: AsyncSession, *, owner_id: uuid.UUID, skip: int = 0, limit: int = 100
    ) -> List[Task]:
        """
        Get tasks filtered by owner ID
        """
        statement = (
            select(Task)
            .where(Task.user_id == owner_id)
            .offset(skip)
            .limit(limit)
        )
        result = await db.execute(statement)
        return result.scalars().all()

    async def get_by_owner_and_id(
        self, db: AsyncSession, *, task_id: uuid.UUID, owner_id: uuid.UUID
    ) -> Optional[Task]:
        """
        Get a specific task by ID and owner ID to enforce ownership
        """
        statement = select(Task).where(
            Task.id == task_id, Task.user_id == owner_id
        )
        result = await db.execute(statement)
        return result.scalar_one_or_none()

    async def update_with_owner(
        self,
        db: AsyncSession,
        *,
        db_obj: Task,
        obj_in: TaskUpdate,
        owner_id: uuid.UUID
    ) -> Optional[Task]:
        """
        Update a task if it belongs to the specified owner
        """
        # Verify ownership
        if db_obj.user_id != owner_id:
            return None

        obj_data = obj_in.dict(exclude_unset=True)
        for field in obj_data:
            setattr(db_obj, field, obj_data[field])

        # Update the updated_at timestamp
        from datetime import datetime
        db_obj.updated_at = datetime.utcnow()

        db.add(db_obj)
        await db.commit()
        await db.refresh(db_obj)
        return db_obj

    async def remove_with_owner(
        self, db: AsyncSession, *, task_id: uuid.UUID, owner_id: uuid.UUID
    ) -> Optional[Task]:
        """
        Remove a task if it belongs to the specified owner
        """
        # First, check if the task exists and belongs to the user
        statement = select(Task).where(
            Task.id == task_id, Task.user_id == owner_id
        )
        result = await db.execute(statement)
        obj = result.scalar_one_or_none()

        if obj:
            # Task exists and belongs to the user, so delete it
            await db.delete(obj)
            await db.flush()  # Ensure the deletion is processed
            await db.commit()
            return obj

        return None

    async def toggle_completion(
        self, db: AsyncSession, *, task_id: uuid.UUID, owner_id: uuid.UUID, completed: bool
    ) -> Optional[Task]:
        """
        Toggle the completion status of a task
        """
        try:
            statement = select(Task).where(
                Task.id == task_id, Task.user_id == owner_id
            )
            result = await db.execute(statement)
            obj = result.scalar_one_or_none()

            if obj:
                obj.completed = completed
                from datetime import datetime
                obj.updated_at = datetime.now()
                # Don't need db.add() for existing objects, just commit the changes
                await db.commit()
                # Only refresh if commit was successful
                try:
                    await db.refresh(obj)
                except Exception as refresh_error:
                    # If refresh fails, just return the object with updated values
                    print(f"Refresh error: {refresh_error}")
                    pass
                return obj

            return None
        except Exception as e:
            # Re-raise the exception to be handled by the API endpoint
            raise e

# Initialize the task CRUD instance
task = TaskCRUD(Task)