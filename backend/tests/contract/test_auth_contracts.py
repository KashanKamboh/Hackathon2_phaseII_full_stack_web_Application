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


def test_auth_token_contract(client):
    """Test that auth token endpoint follows expected contract"""
    # Test that endpoint exists and returns expected format
    response = client.post("/api/auth/token")

    # Should return either validation error (422) or unauthorized (401)
    # depending on whether we provide credentials
    assert response.status_code in [401, 422, 405]  # 405 if method not allowed


def test_auth_verify_contract(client):
    """Test that auth verify endpoint follows expected contract"""
    # Call without auth token (should fail)
    response = client.get("/api/auth/verify")
    assert response.status_code == 401

    # Call with valid auth token (should succeed)
    token_data = {"sub": "testuser123"}
    token = create_access_token(data=token_data)

    response = client.get("/api/auth/verify",
                         headers={"Authorization": f"Bearer {token}"})

    assert response.status_code == 200

    # Verify response format matches contract
    json_response = response.json()
    assert "success" in json_response
    assert "data" in json_response
    assert "message" in json_response
    assert json_response["success"] is True

    # Verify data structure
    data = json_response["data"]
    assert "user_id" in data
    assert "authenticated" in data
    assert data["user_id"] == "testuser123"
    assert data["authenticated"] is True


def test_task_endpoints_require_auth_contract(client):
    """Test that task endpoints require authentication and return expected error format"""
    # Try to access any task endpoint without auth
    response = client.get("/api/testuser/tasks")

    assert response.status_code == 401

    # Verify error response format
    error_response = response.json()
    assert "success" in error_response
    assert "error" in error_response
    assert error_response["success"] is False

    error = error_response["error"]
    assert "code" in error or "message" in error


def test_task_endpoints_return_expected_format_with_auth(client):
    """Test that task endpoints return expected format when authenticated"""
    # Create a valid token
    token_data = {"sub": "testuser"}
    token = create_access_token(data=token_data)

    # Access endpoint with valid auth
    response = client.get("/api/testuser/tasks",
                         headers={"Authorization": f"Bearer {token}"})

    # Should return either success or not found (if no tasks exist)
    # but should follow the expected response format
    assert response.status_code in [200, 404, 422]

    if response.status_code == 200:
        # Verify response format
        json_response = response.json()
        assert "success" in json_response
        assert "data" in json_response
        assert "message" in json_response
        assert json_response["success"] is True


def test_cross_user_access_returns_forbidden_contract(client):
    """Test that cross-user access attempts return 403 Forbidden with expected format"""
    # Create a token for user1
    token_data = {"sub": "user1"}
    token = create_access_token(data=token_data)

    # Try to access user2's data (should return 403)
    response = client.get("/api/user2/tasks",
                         headers={"Authorization": f"Bearer {token}"})

    assert response.status_code == 403

    # Verify error response format
    error_response = response.json()
    assert "success" in error_response
    assert "error" in error_response or "detail" in error_response
    assert error_response["success"] is False


def test_error_responses_follow_standard_format():
    """Test that all error responses follow the standard format"""
    client = TestClient(app)

    # Test unauthorized error format
    response = client.get("/api/testuser/tasks")
    error_response = response.json()

    assert isinstance(error_response, dict)
    assert "success" in error_response
    assert error_response["success"] is False

    # Either error object or detail message should be present
    assert "error" in error_response or "detail" in error_response

    if "error" in error_response:
        error_obj = error_response["error"]
        assert isinstance(error_obj, dict)
        # Error object should have code and/or message
        assert "code" in error_obj or "message" in error_obj