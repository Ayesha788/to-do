import re
from typing import Dict, List

def validate_password_strength(password: str) -> Dict[str, bool]:
    """
    Validates password strength based on requirements:
    - Minimum 8 characters
    - At least one uppercase letter
    - At least one lowercase letter
    - At least one special character
    - At least one number
    """
    errors = []

    # Check minimum length
    if len(password) < 8:
        errors.append("Password must be at least 8 characters long")

    # Check for uppercase letter
    if not re.search(r'[A-Z]', password):
        errors.append("Password must contain at least one uppercase letter")

    # Check for lowercase letter
    if not re.search(r'[a-z]', password):
        errors.append("Password must contain at least one lowercase letter")

    # Check for special character
    if not re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
        errors.append("Password must contain at least one special character (!@#$%^&*(),.?\":{}|<>)")

    # Check for number
    if not re.search(r'\d', password):
        errors.append("Password must contain at least one number")

    return {
        "is_valid": len(errors) == 0,
        "errors": errors
    }

def is_password_strong(password: str) -> bool:
    """
    Returns True if password meets all strength requirements
    """
    result = validate_password_strength(password)
    return result["is_valid"]