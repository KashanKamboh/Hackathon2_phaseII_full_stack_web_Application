from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from src.api import task_endpoints
from src.api.auth_endpoints import router as auth_router
from src.database.database import engine, create_db_and_tables
from src.models.task_model import Task  # Import to register the model
from sqlmodel import SQLModel
from src.utils.logging_config import logger
import os

# Create the FastAPI app
app = FastAPI(
    title="Todo App API",
    description="Secure REST API for user-scoped task management",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Create database tables
@app.on_event("startup")
def on_startup():
    """Create database tables on startup"""
    logger.info("Starting up Todo App API")
    create_db_and_tables()

@app.on_event("shutdown")
def on_shutdown():
    """Cleanup on shutdown"""
    logger.info("Shutting down Todo App API")

# Global exception handler to standardize error responses
@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    # Standardize error response format
    error_response = {
        "success": False,
        "error": {
            "code": f"HTTP_{exc.status_code}",
            "message": exc.detail
        } if isinstance(exc.detail, str) else exc.detail
    }

    # Log the error
    logger.error(f"HTTP Exception {exc.status_code}: {exc.detail}")

    return JSONResponse(
        status_code=exc.status_code,
        content=error_response
    )

# Include API routes
app.include_router(task_endpoints.router, prefix="/api")
app.include_router(auth_router, prefix="/api")

@app.get("/")
def read_root():
    return {"message": "Welcome to the Todo App API"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)