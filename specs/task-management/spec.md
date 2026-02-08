# Specification: Task Management & Database Integration

## Overview
This specification defines the task management functionality for the Phase II Todo Full-Stack Web Application. The feature enables persistent storage of tasks in Neon Serverless PostgreSQL, with proper user ownership enforcement and CRUD operations accessible via RESTful API endpoints.

## User Stories
- As an authenticated user, I want to create tasks that are securely stored in the database
- As an authenticated user, I want to view only my own tasks
- As an authenticated user, I want to update my tasks (title, description, status)
- As an authenticated user, I want to delete my tasks
- As an authenticated user, I want to mark my tasks as completed/incomplete
- As a developer, I want the system to enforce task ownership at the database level

## Functional Requirements

### 1. Task Storage (Persistent)
- Tasks must be stored in Neon Serverless PostgreSQL database
- Each task must have a unique identifier (UUID)
- Each task must be associated with an authenticated user ID
- Tasks must persist across application restarts

### 2. Task Ownership Enforcement
- Each task must be linked to a specific user account
- Users can only access tasks they own
- Database-level constraints must prevent unauthorized access
- API endpoints must validate user ownership before operations

### 3. Task CRUD Operations
#### 3.1 Create Task
- Endpoint: `POST /api/tasks`
- Request body: `{ title: string, description?: string, completed?: boolean }`
- Response: `{ id: string, userId: string, title: string, description: string, completed: boolean, createdAt: timestamp, updatedAt: timestamp }`
- HTTP Status: 201 Created

#### 3.2 Read Tasks
- Endpoint: `GET /api/tasks`
- Query params: `?completed=[true|false]`, `?limit=number`, `?offset=number`
- Response: Array of task objects matching the authenticated user
- HTTP Status: 200 OK

#### 3.3 Read Single Task
- Endpoint: `GET /api/tasks/{taskId}`
- Response: Single task object if owned by authenticated user
- HTTP Status: 200 OK or 404 Not Found or 403 Forbidden

#### 3.4 Update Task
- Endpoint: `PUT /api/tasks/{taskId}`
- Request body: `{ title?: string, description?: string, completed?: boolean }`
- Response: Updated task object
- HTTP Status: 200 OK or 404 Not Found or 403 Forbidden

#### 3.5 Delete Task
- Endpoint: `DELETE /api/tasks/{taskId}`
- Response: Empty or success confirmation
- HTTP Status: 204 No Content or 404 Not Found or 403 Forbidden

#### 3.6 Complete Task
- Endpoint: `PATCH /api/tasks/{taskId}/complete`
- Request body: `{ completed: boolean }`
- Response: Updated task object
- HTTP Status: 200 OK or 404 Not Found or 403 Forbidden

### 4. Database Schema
#### 4.1 User Table
- `id`: UUID (Primary Key)
- `email`: VARCHAR(255) (Unique, Not Null)
- `name`: VARCHAR(255)
- `created_at`: TIMESTAMP
- `updated_at`: TIMESTAMP

#### 4.2 Task Table
- `id`: UUID (Primary Key)
- `user_id`: UUID (Foreign Key to users.id, Not Null)
- `title`: VARCHAR(255) (Not Null)
- `description`: TEXT
- `completed`: BOOLEAN (Default: false)
- `created_at`: TIMESTAMP
- `updated_at`: TIMESTAMP

### 5. API Contract
- Base URL: `/api/v1/`
- Authentication: JWT Bearer token in Authorization header
- Content-Type: application/json
- Response format: JSON

## Non-Functional Requirements

### 1. Performance
- API response time under 500ms for 95th percentile
- Support for concurrent users accessing their own tasks

### 2. Security
- All endpoints require authentication
- Task ownership validation on every request
- Input validation for all request bodies
- SQL injection prevention through ORM usage

### 3. Reliability
- Database connections use connection pooling
- Proper error handling with appropriate HTTP status codes
- Consistent data integrity through foreign key constraints

### 4. Scalability
- Designed for Neon Serverless PostgreSQL scaling
- Efficient querying with proper indexing

## Technical Constraints
- Backend framework: FastAPI
- ORM: SQLModel
- Database: Neon Serverless PostgreSQL
- Authentication: JWT tokens via Better Auth
- All database operations must be asynchronous
- Request/response validation using Pydantic models

## Success Criteria
- [ ] Tasks are stored persistently in Neon PostgreSQL
- [ ] Each task is associated with a specific authenticated user
- [ ] Users can create, read, update, delete, and complete tasks
- [ ] All task queries are filtered by authenticated user ID
- [ ] Task ownership is enforced on every database operation
- [ ] API endpoints return correct HTTP status codes
- [ ] Request and response data are fully validated
- [ ] Database schema supports required relationships and constraints
- [ ] All endpoints require authentication and validate ownership
- [ ] Error handling follows HTTP standards

## Acceptance Tests
- [ ] Unauthenticated requests return 401 Unauthorized
- [ ] Authenticated users can create tasks
- [ ] Users can only read their own tasks
- [ ] Users can update their own tasks
- [ ] Users can delete their own tasks
- [ ] Users cannot access tasks belonging to other users
- [ ] Database constraints prevent orphaned tasks
- [ ] Task completion state can be toggled
- [ ] Pagination works correctly for task lists
- [ ] Invalid request data returns 400 Bad Request