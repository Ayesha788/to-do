from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from sqlmodel import Session
from database.connection import get_session, create_db_and_tables
from auth.jwt import get_current_user, verify_jwt_token
from auth.data_isolation import verify_user_owns_resource
from models.user import User, UserRead
from typing import List
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="Todo API with Authentication", version="1.0.0")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
def on_startup():
    """Create database tables on startup"""
    create_db_and_tables()

@app.get("/")
def read_root():
    """Health check endpoint"""
    return {"message": "Welcome to the Todo API with Authentication"}

@app.get("/users/me", response_model=UserRead)
async def read_users_me(current_user: User = Depends(get_current_user)):
    """Get current user's information"""
    return current_user

@app.get("/protected")
async def protected_endpoint(token_data: dict = Depends(verify_jwt_token)):
    """Example of a protected endpoint that only requires authentication"""
    return {"message": "This is a protected endpoint", "user_data": token_data}

# Example of a user-specific resource endpoint
@app.get("/user-data")
async def get_user_specific_data(current_user: User = Depends(get_current_user)):
    """Example endpoint that returns only the current user's data"""
    # This would typically query a specific data model associated with the user
    return {
        "message": f"This data belongs to user {current_user.email}",
        "user_id": current_user.id,
        "data": []  # Would be populated with user-specific data
    }

# Example of an endpoint that validates user ownership of a resource
@app.get("/resource/{resource_id}")
async def get_user_resource(
    resource_id: str,
    current_user: User = Depends(get_current_user)
):
    """Example endpoint that validates the user owns the requested resource"""
    # In a real implementation, this would check if the resource belongs to the user
    # For now, we'll simulate the validation
    # verify_user_owns_resource(current_user, resource_id)

    return {
        "message": "Resource accessed successfully",
        "resource_id": resource_id,
        "owner_id": current_user.id
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=int(os.getenv("PORT", 8000)),
        reload=True
    )