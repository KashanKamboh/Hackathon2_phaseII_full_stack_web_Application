# Quickstart Guide: Todo App Backend API

## Prerequisites
- Python 3.11+
- pip package manager
- Access to Neon PostgreSQL instance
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
Create a `.env` file with the following variables:
```env
DATABASE_URL=your_neon_postgresql_connection_string
JWT_SECRET_KEY=your_secure_jwt_secret_key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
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

## API Endpoints Overview

### Authentication Required
All endpoints require a valid JWT token in the Authorization header:
```
Authorization: Bearer <your-jwt-token>
```

### Available Endpoints

#### Task Management
- `GET /api/{user_id}/tasks` - Retrieve all tasks for the user
- `POST /api/{user_id}/tasks` - Create a new task
- `GET /api/{user_id}/tasks/{id}` - Retrieve a specific task
- `PUT /api/{user_id}/tasks/{id}` - Update a specific task
- `DELETE /api/{user_id}/tasks/{id}` - Delete a specific task
- `PATCH /api/{user_id}/tasks/{id}/complete` - Update task completion status

## Testing the API

### Using curl
```bash
# Get all tasks for a user
curl -H "Authorization: Bearer YOUR_JWT_TOKEN" \
     http://localhost:8000/api/user123/tasks

# Create a new task
curl -X POST -H "Authorization: Bearer YOUR_JWT_TOKEN" \
     -H "Content-Type: application/json" \
     -d '{"title": "Sample Task", "description": "Sample Description"}' \
     http://localhost:8000/api/user123/tasks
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
```

## Running Tests
```bash
# Run all tests
pytest

# Run unit tests
pytest tests/unit/

# Run integration tests
pytest tests/integration/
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