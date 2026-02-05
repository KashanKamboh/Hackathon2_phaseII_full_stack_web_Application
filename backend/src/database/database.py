from sqlalchemy import create_engine
from sqlalchemy.pool import StaticPool
from sqlmodel import Session, SQLModel
from typing import Generator
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Get database URL from environment
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./todo_app.db")

# Create engine based on database type
if DATABASE_URL.startswith("postgresql"):
    # For PostgreSQL/Neon, we don't use StaticPool as it's not compatible
    engine = create_engine(DATABASE_URL)
else:
    # Use SQLite for local development/testing
    engine = create_engine(
        DATABASE_URL,
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )

# Create all tables
def create_db_and_tables():
    """
    Create database tables on startup
    """
    SQLModel.metadata.create_all(bind=engine)

def get_session() -> Generator[Session, None, None]:
    """
    Get database session for dependency injection
    """
    with Session(engine) as session:
        yield session