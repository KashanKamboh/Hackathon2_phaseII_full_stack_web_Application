# Quickstart Guide: Authentication & Secure API Integration

## Prerequisites
- Python 3.11+
- pip package manager
- Access to Neon PostgreSQL instance
- Better Auth configured for frontend
- Environment variables configured

## Setup Instructions

### 1. Clone and Navigate
```bash
git clone <repository-url>
cd <repository-directory>
```

### 2. Create Virtual Environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables
Update your `.env` file with the following variables:
```env
# JWT Configuration
JWT_SECRET_KEY=your-super-secret-jwt-key-change-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# Better Auth Integration
BETTER_AUTH_SECRET=your-better-auth-secret-key
BETTER_AUTH_ISSUER=your-app-domain.com

# Database Configuration
DATABASE_URL=your_neon_postgresql_connection_string
```

### 5. Initialize Database
```bash
# Run database migrations
alembic upgrade head
```

### 6. Start the Application
```bash
uvicorn main:app --reload --port 8000
```

## Authentication Flow Overview

### 1. User Login (Frontend)
```javascript
// User logs in through Better Auth
const { data, error } = await signIn('credentials', {
  email: 'user@example.com',
  password: 'password',
  redirect: false
});
```

### 2. JWT Token Generation (Better Auth)
- Better Auth validates credentials
- Generates JWT token with user claims
- Returns token to frontend

### 3. API Request with Token (Frontend)
```javascript
// Include JWT token in all API requests
fetch('/api/user123/tasks', {
  headers: {
    'Authorization': 'Bearer ' + jwtToken,
    'Content-Type': 'application/json'
  }
});
```

### 4. Token Verification (Backend)
- FastAPI middleware extracts JWT from Authorization header
- Verifies token signature using shared secret
- Extracts user identity from token claims
- Attaches user context to request

### 5. Authorized API Processing
- API endpoint receives authenticated user context
- Filters data based on authenticated user ID
- Returns appropriate response

## Testing the Authentication System

### Using curl
```bash
# Get a valid JWT token first (simulate login)
TOKEN="your-jwt-token-here"

# Make authenticated API request
curl -H "Authorization: Bearer $TOKEN" \
     http://localhost:8000/api/user123/tasks

# Test unauthorized access
curl http://localhost:8000/api/user123/tasks  # Should return 401
```

### Using Python requests
```python
import requests

headers = {
    "Authorization": "Bearer YOUR_JWT_TOKEN",
    "Content-Type": "application/json"
}

response = requests.get("http://localhost:8000/api/user123/tasks", headers=headers)
print(response.json())

# Test unauthorized access
response_unauth = requests.get("http://localhost:8000/api/user123/tasks")
assert response_unauth.status_code == 401
```

## Running Authentication Tests
```bash
# Run all authentication tests
pytest tests/unit/test_auth_service.py

# Run integration tests
pytest tests/integration/test_auth_endpoints.py

# Run all tests
pytest
```

## Development Commands
```bash
# Format code
black .

# Lint code
flake8

# Generate API documentation
# Documentation available at http://localhost:8000/docs when running
```

## Troubleshooting

### Common Issues

1. **401 Unauthorized Errors**
   - Verify JWT token is properly formatted
   - Check that token hasn't expired
   - Ensure Authorization header is correctly set

2. **Token Validation Failures**
   - Verify JWT_SECRET_KEY matches between frontend and backend
   - Check token signing algorithm (HS256)

3. **User Data Isolation Issues**
   - Verify that JWT subject (sub) is used for user identification
   - Ensure API endpoints filter by authenticated user ID, not path parameter