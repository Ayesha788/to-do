from fastapi import HTTPException, status
from models.user import User
from typing import Union, TypeVar
from sqlmodel import Session
import uuid

T = TypeVar('T')

def verify_user_owns_resource(
    current_user: User,
    resource_user_id: Union[str, uuid.UUID],
    resource_type: str = "resource"
) -> bool:
    """
    Verify that the current user owns the specified resource
    """
    # Convert both to string for comparison if needed
    current_user_id_str = str(current_user.id) if isinstance(current_user.id, uuid.UUID) else str(current_user.id)
    resource_user_id_str = str(resource_user_id) if isinstance(resource_user_id, uuid.UUID) else str(resource_user_id)

    if current_user_id_str != resource_user_id_str:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=f"You are not authorized to access this {resource_type}"
        )

    return True

def filter_user_data_query(
    session: Session,
    model_class: T,
    current_user: User
) -> list[T]:
    """
    Filter query results to only include data owned by the current user
    """
    # This assumes the model has a user_id field
    # Implementation would vary depending on the specific model structure
    try:
        # Query all items of the specified model type for the current user
        results = session.query(model_class).filter(model_class.user_id == current_user.id).all()
        return results
    except AttributeError:
        # If the model doesn't have a user_id field, return an empty list or raise an error
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"{model_class.__name__} does not have a user_id field for data isolation"
        )

def get_user_specific_resource(
    session: Session,
    model_class: T,
    resource_id: Union[int, str, uuid.UUID],
    current_user: User
):
    """
    Get a specific resource that belongs to the current user
    """
    # This assumes the model has id and user_id fields
    resource = session.query(model_class).filter(
        model_class.id == resource_id,
        model_class.user_id == current_user.id
    ).first()

    if not resource:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"{model_class.__name__} not found or does not belong to you"
        )

    return resource

def create_user_resource(
    session: Session,
    resource_data: dict,
    current_user: User
) -> T:
    """
    Create a resource associated with the current user
    """
    # Add the current user's ID to the resource data
    resource_data['user_id'] = current_user.id

    # Create and save the resource
    resource = resource_data  # This would need to be adapted based on the specific model
    session.add(resource)
    session.commit()
    session.refresh(resource)

    return resource

def update_user_resource(
    session: Session,
    model_class: T,
    resource_id: Union[int, str, uuid.UUID],
    update_data: dict,
    current_user: User
) -> T:
    """
    Update a resource that belongs to the current user
    """
    # Get the resource ensuring it belongs to the current user
    resource = get_user_specific_resource(session, model_class, resource_id, current_user)

    # Update the resource with the new data
    for key, value in update_data.items():
        setattr(resource, key, value)

    session.add(resource)
    session.commit()
    session.refresh(resource)

    return resource

def delete_user_resource(
    session: Session,
    model_class: T,
    resource_id: Union[int, str, uuid.UUID],
    current_user: User
) -> bool:
    """
    Delete a resource that belongs to the current user
    """
    # Get the resource ensuring it belongs to the current user
    resource = get_user_specific_resource(session, model_class, resource_id, current_user)

    session.delete(resource)
    session.commit()

    return True