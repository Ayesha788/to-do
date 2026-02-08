from functools import wraps
from fastapi import HTTPException, Depends, status
from typing import Callable, Any
from auth.jwt import get_current_user
from models.user import User

def require_authentication(func: Callable) -> Callable:
    """
    Decorator to require authentication for API endpoints
    """
    @wraps(func)
    async def wrapper(*args, **kwargs):
        # This decorator ensures the user is authenticated
        # The authentication check is performed via dependency injection
        current_user: User = kwargs.get('current_user')
        if current_user is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Authentication required",
                headers={"WWW-Authenticate": "Bearer"},
            )
        return await func(*args, **kwargs)

    # Add the current_user dependency to the function
    wrapper.__annotations__['current_user'] = User
    if hasattr(func, '__annotations__'):
        wrapper.__annotations__.update(func.__annotations__)

    return wrapper

def require_same_user_or_admin(resource_user_id_param: str = "user_id"):
    """
    Dependency to ensure the authenticated user can only access their own data
    or is an admin (admin functionality can be extended later)
    """
    async def check_user_access(
        current_user: User = Depends(get_current_user),
        resource_user_id: str = None  # This would come from path params, query params, etc.
    ):
        # Get the resource_user_id from wherever it's passed (path, query, body)
        # For this implementation, we'll assume it's passed as a parameter
        # In practice, this would need to be more flexible

        if current_user.id != resource_user_id and not current_user.is_superuser:  # is_superuser would need to be added to User model
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Not authorized to access this resource"
            )

        return current_user

    return check_user_access

# Alternative implementation as a more generic protected endpoint function
def protected_endpoint(user_check_func: Callable = None):
    """
    Generic decorator for protected endpoints that allows custom user validation
    """
    def decorator(func: Callable) -> Callable:
        @wraps(func)
        async def wrapper(*args, **kwargs):
            current_user: User = kwargs.get('current_user')

            if current_user is None:
                raise HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZED,
                    detail="Authentication required",
                    headers={"WWW-Authenticate": "Bearer"},
                )

            # If a custom user check function is provided, run it
            if user_check_func:
                await user_check_func(current_user, **kwargs)

            return await func(*args, **kwargs)

        # Ensure the current_user is available to the wrapped function
        wrapper.__annotations__['current_user'] = User
        if hasattr(func, '__annotations__'):
            wrapper.__annotations__.update(func.__annotations__)

        return wrapper
    return decorator