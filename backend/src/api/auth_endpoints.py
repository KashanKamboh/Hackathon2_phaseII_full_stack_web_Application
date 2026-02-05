from fastapi import APIRouter, Depends, HTTPException, status, Header, Form
from fastapi.security import HTTPBearer
from sqlmodel import Session
from ..database.database import get_session
from ..services.auth_service import AuthService
from ..models.auth_models import AuthRequest, AuthResponse, TokenData
from ..models.user_model import UserCreate
from ..auth.jwt_auth import get_current_user, verify_token, create_access_token


router = APIRouter()
security = HTTPBearer()


@router.post("/auth/login", response_model=dict)
def login(email: str = Form(...), password: str = Form(...), session: Session = Depends(get_session)):
    """
    Authenticate user with email and password and return JWT token
    """
    # Authenticate user using email instead of username
    token_data = AuthService.authenticate_user(email, password, session)

    if not token_data:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    return {
        "success": True,
        "token": token_data.access_token,
        "user": {
            "id": token_data.user_id,
            "email": token_data.email
        }
    }


@router.post("/auth/register", response_model=dict)
def register(email: str = Form(...), password: str = Form(...), session: Session = Depends(get_session)):
    """
    Register a new user with email and password, return JWT token
    """
    # Prepare user data for creation
    user_data = {
        "email": email,
        "password": password,
        "username": email.split("@")[0]  # Use part of email as username
    }

    # Create user
    user = AuthService.create_user(user_data, session)

    if not user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already exists",
        )

    # Authenticate the newly created user to return a token
    token_data = AuthService.authenticate_user(email, password, session)

    if not token_data:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Registration successful but could not create token",
        )

    return {
        "success": True,
        "token": token_data.access_token,
        "user": {
            "id": str(user.id),
            "email": user.email
        }
    }


@router.get("/auth/me", response_model=dict)
def get_current_user_info(current_user: str = Depends(get_current_user), session: Session = Depends(get_session)):
    """
    Get current user information
    """
    from sqlmodel import select
    from ..models.user_model import User

    # Fetch user details from database using the user_id from token
    statement = select(User).where(User.id == current_user)
    user = session.exec(statement).first()

    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )

    return {
        "user_id": str(user.id),
        "email": user.email,
        "username": user.username
    }


@router.post("/auth/logout", response_model=dict)
def logout():
    """
    Logout user (currently just returns success, as JWTs are stateless)
    """
    return {
        "success": True,
        "message": "Logged out successfully"
    }


@router.post("/auth/token", response_model=dict)
def token_login(username: str = Form(...), password: str = Form(...), session: Session = Depends(get_session)):
    """
    Authenticate user with username and password and return JWT token
    (Alternative endpoint that matches test expectations)
    """
    # For backward compatibility, also accept email as username
    token_data = AuthService.authenticate_user(username, password, session)

    if not token_data:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username/email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    return {
        "success": True,
        "access_token": token_data.access_token,
        "token_type": "bearer",
        "user": {
            "id": token_data.user_id,
            "username": username
        }
    }


@router.get("/auth/verify", response_model=dict)
def verify_auth(current_user: str = Depends(get_current_user)):
    """
    Verify authentication and return user info
    (Endpoint that matches test expectations)
    """
    return {
        "success": True,
        "data": {
            "user_id": current_user,
            "authenticated": True
        },
        "message": "Token is valid"
    }