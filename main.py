from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from database.core import create_tables
from api.v1.endpoints.tasks import router as tasks_router
from api.v1.endpoints.auth import router as auth_router
from api.exceptions import exception_handlers
from api.middleware.logging import setup_logging_middleware
import uvicorn
import os
from dotenv import load_dotenv

load_dotenv()

@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Lifespan event handler to initialize the database on startup
    """
    # Initialize database tables on startup
    await create_tables()
    yield
    # Cleanup on shutdown if needed
    pass

app = FastAPI(
    title="Todo API",
    description="A secure, user-scoped task management API with Neon PostgreSQL integration",
    version="1.0.0",
    lifespan=lifespan,
    exception_handlers=exception_handlers
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://localhost:3001",
        "http://localhost:3002",
        "http://localhost:3003",
        "http://localhost:3004",
        "http://localhost:3005",
        "http://localhost:3006",
        "http://localhost:3007",
        "http://localhost:3008",
        "http://localhost:3009",
        "http://localhost:3010",
        "http://localhost:3011",
        "http://localhost:3012",
        "http://localhost:3013",
        "http://localhost:3014",
        "http://localhost:3015",
        "http://127.0.0.1:3000",
        "http://127.0.0.1:3001",
        "http://127.0.0.1:3002",
        "http://127.0.0.1:3003",
        "http://127.0.0.1:3004",
        "http://127.0.0.1:3005",
        "http://127.0.0.1:3006",
        "http://127.0.0.1:3007",
        "http://127.0.0.1:3008",
        "http://127.0.0.1:3009",
        "http://127.0.0.1:3010",
        "http://127.0.0.1:3011",
        "http://127.0.0.1:3012",
        "http://127.0.0.1:3013",
        "http://127.0.0.1:3014",
        "http://127.0.0.1:3015",
    ],  # Allow frontend origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Add logging middleware
setup_logging_middleware(app)

# Add rate limiting middleware (temporarily disabled to allow login)
# setup_rate_limit_middleware(app)

# Include API routes
app.include_router(tasks_router, prefix="/api/v1")
app.include_router(auth_router, prefix="/api/v1")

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
    uvicorn.run("main:app", host="0.0.0.0", port=port, reload=True)