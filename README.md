# Todo API - Task Management System

This is a secure, user-scoped task management API built with FastAPI and Neon Serverless PostgreSQL.

## Features

- User authentication with JWT tokens
- Secure task management with user ownership enforcement
- Full CRUD operations for tasks
- Task completion toggling
- Pagination support
- Comprehensive error handling

## API Endpoints

### Tasks
- `POST /api/v1/tasks/` - Create a new task
- `GET /api/v1/tasks/` - List user's tasks (with pagination)
- `GET /api/v1/tasks/{task_id}` - Get a specific task
- `PUT /api/v1/tasks/{task_id}` - Update a task
- `DELETE /api/v1/tasks/{task_id}` - Delete a task
- `PATCH /api/v1/tasks/{task_id}/complete` - Toggle task completion

### Health
- `GET /` - API root
- `GET /health` - Health check

## Setup

1. Install dependencies from requirements.txt
2. Set up your Neon PostgreSQL database
3. Configure environment variables in .env file
4. Run the application with `python main.py`

## Authentication

All endpoints require JWT authentication. Include your JWT token in the Authorization header as: `Authorization: Bearer <token>`

## Database Models

- User: id, email, name, timestamps
- Task: id, user_id (foreign key), title, description, completed, timestamps"# todo-fullstake" 
"# todo-fullstake" 
"# to-do" 
