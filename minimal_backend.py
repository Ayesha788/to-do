from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from api.v1.endpoints.tasks import router as tasks_router
from api.exceptions import exception_handlers
import uvicorn
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Define lifespan to avoid database initialization issues for now
@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Lifespan event handler - simplified for now
    """
    yield
    pass

app = FastAPI(
    title="Todo API",
    description="A secure, user-scoped task management API with Neon PostgreSQL integration",
    version="1.0.0",
    lifespan=lifespan,
    # Disable docs to avoid OpenAPI model issues
    docs_url=None,
    redoc_url=None,
    openapi_url=None
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify your frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API routes
app.include_router(tasks_router, prefix="/api/v1")

@app.get("/")
async def root():
    """
    Root endpoint for the API
    """
    return {"message": "Welcome to the Todo API"}

@app.get("/health")
async def health_check():
    """
    Health check endpoint
    """
    return {"status": "healthy"}

if __name__ == "__main__":
    port = int(os.getenv("PORT", 8000))
    uvicorn.run("minimal_backend:app", host="0.0.0.0", port=port, reload=True)