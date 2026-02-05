import pytest
from datetime import timedelta
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from src.auth.jwt_auth import create_access_token, verify_token
from src.models.auth_models import TokenData


def test_create_access_token():
    """Test creating an access token with valid data"""
    data = {"sub": "testuser123"}
    token = create_access_token(data=data)

    assert isinstance(token, str)
    assert len(token) > 0


def test_create_access_token_with_expiration():
    """Test creating an access token with custom expiration"""
    data = {"sub": "testuser123"}
    expires_delta = timedelta(minutes=15)
    token = create_access_token(data=data, expires_delta=expires_delta)

    assert isinstance(token, str)
    assert len(token) > 0


def test_verify_valid_token():
    """Test verifying a valid token"""
    data = {"sub": "testuser123"}
    token = create_access_token(data=data)

    token_data = verify_token(token)

    assert token_data is not None
    assert token_data.user_id == "testuser123"


def test_verify_invalid_token():
    """Test verifying an invalid token"""
    from fastapi import HTTPException

    invalid_token = "invalid.token.string"

    with pytest.raises(HTTPException) as exc_info:
        verify_token(invalid_token)

    assert exc_info.value.status_code == 401


def test_verify_expired_token():
    """Test verifying an expired token"""
    from fastapi import HTTPException
    from datetime import datetime, timedelta
    import os
    from jose import jwt

    # Create an expired token manually
    expired_data = {
        "sub": "testuser123",
        "exp": datetime.utcnow() - timedelta(seconds=1)  # Expired 1 second ago
    }
    secret_key = os.getenv("JWT_SECRET_KEY", "your-super-secret-jwt-key-change-in-production")
    algorithm = os.getenv("ALGORITHM", "HS256")

    expired_token = jwt.encode(expired_data, secret_key, algorithm=algorithm)

    with pytest.raises(HTTPException) as exc_info:
        verify_token(expired_token)

    assert exc_info.value.status_code == 401