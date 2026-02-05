from sqlmodel import SQLModel, Field, Column
from typing import Optional
from datetime import datetime
from pydantic import BaseModel
from enum import Enum

class Task(SQLModel, table=True):
    """
    Task model representing a user's to-do item
    """
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str = Field(min_length=1, max_length=255)
    description: Optional[str] = Field(default=None)
    completed: bool = Field(default=False)
    user_id: str = Field(index=True)  # Index for efficient user-specific queries
    created_at: Optional[datetime] = Field(default_factory=datetime.utcnow)
    updated_at: Optional[datetime] = Field(default_factory=datetime.utcnow)

    def __setattr__(self, name, value):
        """
        Override to automatically update the updated_at field when any attribute changes
        """
        # Check if this is a SQLAlchemy/SQLModel internal attribute to avoid conflicts
        if name.startswith('_'):
            super().__setattr__(name, value)
        elif name != "updated_at":
            # Only update updated_at if this is not the first assignment (when the instance is being constructed)
            try:
                current_updated_at = super().__getattribute__("updated_at")
                super().__setattr__("updated_at", datetime.utcnow())
            except AttributeError:
                # updated_at not set yet, this is during construction
                pass
            super().__setattr__(name, value)
        else:
            super().__setattr__(name, value)

# Pydantic models for API requests and responses
class TaskRead(BaseModel):
    id: int
    title: str
    description: Optional[str]
    completed: bool
    user_id: str
    created_at: datetime
    updated_at: datetime

    model_config = {'from_attributes': True}

class TaskCreate(BaseModel):
    title: str
    description: Optional[str] = None

    model_config = {'from_attributes': True}

class TaskUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    completed: Optional[bool] = None

    model_config = {'from_attributes': True}

class TaskCompletionUpdate(BaseModel):
    completed: bool

    model_config = {'from_attributes': True}