# API Contracts: Auth Fix & UI Upgrade

## Authentication Endpoints

### POST /api/auth/register
Register a new user account

#### Request
```json
{
  "email": "user@example.com",
  "password": "securePassword123"
}
```

#### Response (Success)
```json
{
  "success": true,
  "token": "eyJhbGciOiJIUzI1NiIs...",
  "user": {
    "id": "uuid-string",
    "email": "user@example.com"
  }
}
```

#### Response (Error)
```json
{
  "success": false,
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Invalid email format or weak password"
  }
}
```

#### HTTP Status Codes
- 200: Registration successful
- 400: Validation error
- 409: User already exists

---

### POST /api/auth/login
Authenticate user and return JWT token

#### Request
```json
{
  "email": "user@example.com",
  "password": "securePassword123"
}
```

#### Response (Success)
```json
{
  "success": true,
  "token": "eyJhbGciOiJIUzI1NiIs...",
  "user": {
    "id": "uuid-string",
    "email": "user@example.com"
  }
}
```

#### Response (Error)
```json
{
  "success": false,
  "error": {
    "code": "INVALID_CREDENTIALS",
    "message": "Incorrect email or password"
  }
}
```

#### HTTP Status Codes
- 200: Login successful
- 400: Validation error
- 401: Invalid credentials
- 422: Unprocessable entity

---

### POST /api/auth/logout
Logout user and invalidate session

#### Request Headers
```
Authorization: Bearer {token}
```

#### Response
```json
{
  "success": true,
  "message": "Logged out successfully"
}
```

#### HTTP Status Codes
- 200: Logout successful
- 401: Invalid or expired token

---

### GET /api/auth/me
Get current user information

#### Request Headers
```
Authorization: Bearer {token}
```

#### Response (Success)
```json
{
  "user": {
    "id": "uuid-string",
    "email": "user@example.com"
  }
}
```

#### Response (Error)
```json
{
  "success": false,
  "error": {
    "code": "UNAUTHORIZED",
    "message": "Invalid or expired token"
  }
}
```

#### HTTP Status Codes
- 200: User information retrieved
- 401: Invalid or expired token

---

## Task Endpoints (User-Isolated)

### GET /api/{user_id}/tasks
Get tasks for a specific user

#### Request Headers
```
Authorization: Bearer {token}
```

#### Response
```json
{
  "tasks": [
    {
      "id": "uuid-string",
      "title": "Sample Task",
      "description": "Task description",
      "completed": false,
      "created_at": "2026-02-04T10:00:00Z",
      "updated_at": "2026-02-04T10:00:00Z"
    }
  ]
}
```

#### HTTP Status Codes
- 200: Tasks retrieved successfully
- 401: Invalid or expired token
- 403: User not authorized for this user_id

---

### POST /api/{user_id}/tasks
Create a new task for a user

#### Request Headers
```
Authorization: Bearer {token}
```

#### Request Body
```json
{
  "title": "New Task",
  "description": "Task description"
}
```

#### Response
```json
{
  "task": {
    "id": "uuid-string",
    "title": "New Task",
    "description": "Task description",
    "completed": false,
    "created_at": "2026-02-04T10:00:00Z",
    "updated_at": "2026-02-04T10:00:00Z",
    "user_id": "user-uuid-string"
  }
}
```

#### HTTP Status Codes
- 201: Task created successfully
- 400: Validation error
- 401: Invalid or expired token
- 403: User not authorized for this user_id

---

## Error Format Standard

All error responses follow this format:
```json
{
  "success": false,
  "error": {
    "code": "ERROR_CODE_STRING",
    "message": "Human-readable error message"
  }
}
```

### Common Error Codes
- `VALIDATION_ERROR`: Request data doesn't meet requirements
- `INVALID_CREDENTIALS`: Login credentials are incorrect
- `UNAUTHORIZED`: Missing or invalid authentication token
- `FORBIDDEN`: User not authorized for requested resource
- `RESOURCE_NOT_FOUND`: Requested resource doesn't exist
- `INTERNAL_ERROR`: Unexpected server error occurred