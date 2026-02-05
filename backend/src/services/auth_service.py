from typing import Optional
from datetime import datetime, timedelta
from ..models.auth_models import TokenData, AuthResponse
from ..auth.jwt_auth import create_access_token, verify_token
from sqlmodel import Session, select
from ..models.user_model import User, UserLogin, verify_password, get_password_hash
from uuid import UUID
import uuid


class AuthService:
    """
    Service class for handling authentication-related business logic
    """

    @staticmethod
    def authenticate_user(username: str, password: str, session: Session) -> Optional[AuthResponse]:
        """
        Authenticate a user with username and password
        Looks up the user in the database and verifies the password
        """
        # Find user by username or email
        statement = select(User).where((User.username == username) | (User.email == username))
        user = session.exec(statement).first()

        if not user or not verify_password(password, user.hashed_password):
            return None

        # Create a token for the user with user details
        data = {
            "sub": str(user.id),  # Use UUID as subject
            "username": user.username,
            "email": user.email,
            "user_id": str(user.id)
        }
        token = create_access_token(data=data)

        return AuthResponse(
            access_token=token,
            token_type="bearer",
            user_id=str(user.id),
            username=user.username,
            email=user.email
        )

    @staticmethod
    def create_user(user_create: dict, session: Session) -> Optional[User]:
        """
        Create a new user with hashed password
        """
        # Check if user already exists
        existing_user = session.exec(
            select(User).where((User.username == user_create["username"]) | (User.email == user_create["email"]))
        ).first()

        if existing_user:
            return None

        # Hash the password
        hashed_password = get_password_hash(user_create["password"])

        # Create the new user
        db_user = User(
            username=user_create["username"],
            email=user_create["email"],
            full_name=user_create.get("full_name"),
            hashed_password=hashed_password
        )

        session.add(db_user)
        session.commit()
        session.refresh(db_user)

        return db_user

    @staticmethod
    def validate_token(token: str) -> Optional[TokenData]:
        """
        Validate an authentication token
        """
        try:
            token_data = verify_token(token)
            return token_data
        except Exception:
            return None

    @staticmethod
    def get_user_permissions(user_id: str) -> list:
        """
        Get permissions for a specific user
        """
        # In a real implementation, this would fetch permissions from a database
        # For now, returning a default set of permissions
        return ["read", "write", "update", "delete"]