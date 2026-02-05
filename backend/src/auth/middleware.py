from fastapi import Request, HTTPException, status
from fastapi.responses import JSONResponse
from .jwt_auth import verify_token
from typing import Optional
import time
import logging


logger = logging.getLogger(__name__)


class AuthMiddleware:
    """
    Authentication middleware to handle JWT token validation
    """

    def __init__(self, app):
        self.app = app

    async def __call__(self, scope, receive, send):
        if scope["type"] != "http":
            return await self.app(scope, receive, send)

        request = Request(scope)

        # Get the path and method
        path = request.url.path
        method = request.method

        # Skip authentication for certain paths
        if self.should_skip_auth(path, method):
            return await self.app(scope, receive, send)

        # Get the authorization header
        auth_header = request.headers.get("authorization")
        if not auth_header:
            response = JSONResponse(
                status_code=status.HTTP_401_UNAUTHORIZED,
                content={
                    "success": False,
                    "error": {
                        "code": "AUTH_TOKEN_MISSING",
                        "message": "No JWT token provided in request"
                    }
                }
            )
            return await response(scope, receive, send)

        try:
            # Extract token from header (assuming "Bearer <token>" format)
            if auth_header.startswith("Bearer "):
                token = auth_header[7:]  # Remove "Bearer " prefix
            else:
                token = auth_header

            # Verify the token
            token_data = verify_token(token)

            # Add user info to request state for downstream handlers
            scope["auth_user_id"] = token_data.user_id

            # Log successful authentication
            logger.info(f"Successful authentication for user: {token_data.user_id}")

        except HTTPException:
            # Re-raise HTTP exceptions (these are already properly formatted)
            response = JSONResponse(
                status_code=status.HTTP_401_UNAUTHORIZED,
                content={
                    "success": False,
                    "error": {
                        "code": "AUTH_TOKEN_INVALID",
                        "message": "Invalid JWT token provided"
                    }
                }
            )
            return await response(scope, receive, send)
        except Exception as e:
            # Handle any other exception during token verification
            logger.error(f"Token verification error: {str(e)}")
            response = JSONResponse(
                status_code=status.HTTP_401_UNAUTHORIZED,
                content={
                    "success": False,
                    "error": {
                        "code": "AUTH_TOKEN_INVALID",
                        "message": "Invalid JWT token provided"
                    }
                }
            )
            return await response(scope, receive, send)

        # Continue with the request
        return await self.app(scope, receive, send)

    def should_skip_auth(self, path: str, method: str) -> bool:
        """
        Determine if authentication should be skipped for the given path and method
        """
        # Skip authentication for health checks, root path, and auth endpoints
        skip_paths = [
            "/health",
            "/docs",
            "/redoc",
            "/openapi.json",
            "/api/auth/token",  # Allow login without auth
        ]

        for skip_path in skip_paths:
            if path.startswith(skip_path):
                return True

        # Additional methods that might not require auth
        if method == "OPTIONS":
            return True

        return False


# Rate limiting middleware for auth endpoints
class RateLimitMiddleware:
    """
    Simple rate limiting middleware to prevent brute force attacks
    """
    def __init__(self, app, max_requests: int = 10, window_seconds: int = 60):
        self.app = app
        self.max_requests = max_requests
        self.window_seconds = window_seconds
        self.requests = {}  # In-memory storage (use Redis in production)

    async def __call__(self, scope, receive, send):
        if scope["type"] != "http":
            return await self.app(scope, receive, send)

        request = Request(scope)
        client_ip = request.client.host
        path = request.url.path

        # Only apply rate limiting to auth endpoints
        if not path.startswith("/api/auth"):
            return await self.app(scope, receive, send)

        current_time = time.time()

        # Clean old requests
        if client_ip in self.requests:
            self.requests[client_ip] = [
                req_time for req_time in self.requests[client_ip]
                if current_time - req_time < self.window_seconds
            ]
        else:
            self.requests[client_ip] = []

        # Add current request
        self.requests[client_ip].append(current_time)

        # Check rate limit
        if len(self.requests[client_ip]) > self.max_requests:
            response = JSONResponse(
                status_code=status.HTTP_429_TOO_MANY_REQUESTS,
                content={
                    "success": False,
                    "error": {
                        "code": "RATE_LIMIT_EXCEEDED",
                        "message": "Rate limit exceeded. Please try again later."
                    }
                }
            )
            return await response(scope, receive, send)

        return await self.app(scope, receive, send)