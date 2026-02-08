from sqlmodel import select
from sqlmodel.ext.asyncio.session import AsyncSession
from models.user import User, UserCreate
from typing import Optional
import uuid

async def create_user(db: AsyncSession, user: User) -> User:
    """
    Create a new user
    """
    db.add(user)
    await db.commit()
    await db.refresh(user)
    return user

async def get_user_by_email(db: AsyncSession, email: str) -> Optional[User]:
    """
    Get a user by email
    """
    statement = select(User).where(User.email == email)
    result = await db.execute(statement)
    user = result.scalar_one_or_none()
    return user

async def get_user_by_id(db: AsyncSession, user_id: uuid.UUID) -> Optional[User]:
    """
    Get a user by ID
    """
    statement = select(User).where(User.id == user_id)
    result = await db.execute(statement)
    user = result.first()
    return user

async def update_user(db: AsyncSession, user_id: uuid.UUID, **kwargs) -> Optional[User]:
    """
    Update a user
    """
    user = await get_user_by_id(db, user_id)
    if user:
        for key, value in kwargs.items():
            setattr(user, key, value)
        db.add(user)
        await db.commit()
        await db.refresh(user)
    return user

async def delete_user(db: AsyncSession, user_id: uuid.UUID) -> bool:
    """
    Delete a user
    """
    user = await get_user_by_id(db, user_id)
    if user:
        await db.delete(user)
        await db.commit()
        return True
    return False