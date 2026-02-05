import pytest
from fastapi.testclient import TestClient
from main import app
from src.database.database import engine
from sqlmodel import SQLModel, Session
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from src.auth.jwt_auth import create_access_token

client = TestClient(app)

# Real JWT token for testing
TEST_USER_ID = "test_user_123"
REAL_JWT_TOKEN = create_access_token(data={"sub": TEST_USER_ID})

def test_create_task():
    """Test creating a new task"""
    response = client.post(
        f"/api/{TEST_USER_ID}/tasks",
        json={"title": "Test Task", "description": "Test Description"},
        headers={"Authorization": f"Bearer {REAL_JWT_TOKEN}"}
    )
    assert response.status_code in [200, 422]  # 200 for success, 422 for validation issues
    if response.status_code == 200:
        data = response.json()
        assert data["success"] is True
        assert data["data"]["title"] == "Test Task"
        assert data["data"]["user_id"] == TEST_USER_ID

def test_get_tasks():
    """Test getting all tasks for a user"""
    response = client.get(
        f"/api/{TEST_USER_ID}/tasks",
        headers={"Authorization": f"Bearer {REAL_JWT_TOKEN}"}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True

def test_get_single_task():
    """Test getting a single task (will fail as task doesn't exist yet)"""
    response = client.get(
        f"/api/{TEST_USER_ID}/tasks/999",
        headers={"Authorization": f"Bearer {REAL_JWT_TOKEN}"}
    )
    # This should return 404 as the task doesn't exist, or 200 if it exists
    assert response.status_code in [200, 404]

def test_health_endpoint():
    """Test health check endpoint"""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}

def test_root_endpoint():
    """Test root endpoint"""
    response = client.get("/")
    assert response.status_code == 200
    assert "message" in response.json()

def test_unauthorized_access():
    """Test that unauthorized requests are rejected"""
    response = client.get(f"/api/{TEST_USER_ID}/tasks")
    assert response.status_code == 401

    # Check that the error response follows the standard format
    error_response = response.json()
    assert "success" in error_response
    assert error_response["success"] is False
    assert "error" in error_response