# Data Model: Frontend UI & Full Integration

## Frontend-Specific Data Structures

### User Session Entity
- **Name**: UserSession
- **Fields**:
  - id: string (user identifier from JWT payload)
  - email: string (user email)
  - name: string (optional user display name)
  - token: string (JWT token for API requests)
  - expiresAt: Date (token expiration timestamp)
- **Relationships**: Maps to backend User entity
- **Validation**: Token must be valid JWT format, email must be valid

### Task Display Entity
- **Name**: TaskDisplay
- **Fields**:
  - id: string (UUID from backend)
  - title: string (task title, required)
  - description: string (optional task description)
  - completed: boolean (completion status)
  - createdAt: Date (timestamp from backend)
  - updatedAt: Date (timestamp from backend)
  - userId: string (owner ID from backend)
- **Relationships**: Owned by single UserSession
- **State Transitions**: completed can be toggled between true/false

### Form State Entity
- **Name**: TaskFormState
- **Fields**:
  - title: string (input value for task title)
  - description: string (input value for task description)
  - errors: Object (validation errors per field)
  - isValid: boolean (overall form validity)
- **Validation**: Title must be 1-255 characters, description optional up to 1000 characters

### API Response Entity
- **Name**: ApiResponse
- **Fields**:
  - success: boolean (request success status)
  - data: any (response payload)
  - error: string (error message if any)
  - statusCode: number (HTTP status code)
- **Validation**: Must include success flag and either data or error

## Client-Side State Entities

### Loading State
- **Name**: LoadingState
- **Fields**:
  - isLoading: boolean (global loading indicator)
  - loadingMessage: string (optional message to show)
- **State Transitions**: isLoading toggles between true/false during API operations

### Error State
- **Name**: ErrorState
- **Fields**:
  - hasError: boolean (whether error exists)
  - errorMessage: string (user-friendly error message)
  - errorType: string (type of error for handling)
- **Validation**: errorType must be one of: auth, network, validation, server