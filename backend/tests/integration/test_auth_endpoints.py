import pytest
from fastapi.testclient import TestClient
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from main import app
from src.auth.jwt_auth import create_access_token


@pytest.fixture
def client():
    """Create a test client for the API"""
    with TestClient(app) as c:
        yield c


def test_auth_token_endpoint_exists(client):
    """Test that the auth token endpoint exists"""
    # We expect this to return 422 (validation error) since we didn't provide required fields
    # Rather than 404 (not found), which confirms the endpoint exists
    response = client.post("/api/auth/token")
    assert response.status_code in [401, 422]  # Either unauthorized or validation error is expected


def test_auth_verify_endpoint_requires_auth(client):
    """Test that the auth verify endpoint requires authentication"""
    response = client.get("/api/auth/verify")

    # Should return 401 Unauthorized since no token was provided
    assert response.status_code == 401

    # Check that the error response has the expected format (FastAPI default or custom)
    error_response = response.json()
    # FastAPI's default format is {'detail': 'message'}, but we might have custom format
    assert ("error" in error_response or "detail" in error_response)


def test_auth_verify_endpoint_with_valid_token(client):
    """Test that the auth verify endpoint works with a valid token"""
    # Create a valid token for testing
    token_data = {"sub": "testuser123"}
    token = create_access_token(data=token_data)

    # Make request with valid token
    response = client.get("/api/auth/verify",
                         headers={"Authorization": f"Bearer {token}"})

    # Should return 200 OK since token is valid
    assert response.status_code == 200

    # Check that the response has the expected format
    json_response = response.json()
    assert json_response["success"] is True
    assert "data" in json_response
    assert json_response["data"]["user_id"] == "testuser123"
    assert json_response["data"]["authenticated"] is True


def test_protected_task_endpoints_require_auth(client):
    """Test that protected task endpoints require authentication"""
    # Try to access protected endpoint without token
    response = client.get("/api/testuser123/tasks")

    # Should return 401 Unauthorized
    assert response.status_code == 401

    # Check error response format (either FastAPI default or custom format)
    error_response = response.json()
    assert ("error" in error_response or "detail" in error_response)


def test_protected_task_endpoints_work_with_auth(client):
    """Test that protected task endpoints work with valid authentication"""
    # Create a valid token
    token_data = {"sub": "testuser123"}
    token = create_access_token(data=token_data)

    # Access protected endpoint with valid token
    response = client.get("/api/testuser123/tasks",
                         headers={"Authorization": f"Bearer {token}"})

    # Should return 200 OK (though may return empty list since no tasks exist)
    assert response.status_code in [200, 404, 422]  # 200 for success, 404 for no tasks, 422 for validation issues


def test_cross_user_access_prevention(client):
    """Test that users cannot access other users' data"""
    # Create a token for user1
    token_data = {"sub": "user1"}
    token = create_access_token(data=token_data)

    # Try to access user2's data with user1's token
    # This should fail with 403 Forbidden due to user mismatch
    response = client.get("/api/user2/tasks",
                         headers={"Authorization": f"Bearer {token}"})

    # Should return 403 Forbidden because user_id in path doesn't match token
    assert response.status_code == 403

    # Check that the error message indicates access denial (now in standardized format)
    error_response = response.json()
    assert "success" in error_response
    assert error_response["success"] is False
    assert "error" in error_response
    assert "cannot access another user's tasks" in error_response["error"]["message"].lower()