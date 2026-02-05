from fastapi import APIRouter, Depends, HTTPException, status, Header
from sqlmodel import Session, select
from typing import List, Optional
from datetime import datetime

from src.database.database import get_session
from src.auth.jwt_auth import get_current_user
from src.models.task_model import Task, TaskRead, TaskCreate, TaskUpdate, TaskCompletionUpdate
from src.services.task_service import TaskService

router = APIRouter()

@router.get("/{user_id}/tasks", response_model=dict)
def get_tasks(
    user_id: str,
    completed: Optional[bool] = None,
    limit: Optional[int] = None,
    offset: Optional[int] = None,
    current_user: str = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """
    Get all tasks for the specified user.
    The user_id in the path must match the user_id from the JWT token.
    """
    # Verify that the user can only access their own tasks
    if user_id != current_user:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied: Cannot access another user's tasks"
        )

    # Get tasks for the current user
    tasks = TaskService.get_tasks_by_user_id(session, current_user, completed, limit, offset)

    return {
        "success": True,
        "data": tasks,
        "message": "Tasks retrieved successfully"
    }

@router.post("/{user_id}/tasks", response_model=dict)
def create_task(
    user_id: str,
    task_create: TaskCreate,
    current_user: str = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """
    Create a new task for the specified user.
    The user_id in the path must match the user_id from the JWT token.
    """
    # Verify that the user can only create tasks for themselves
    if user_id != current_user:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied: Cannot create tasks for another user"
        )

    # Create the task
    task = TaskService.create_task(session, current_user, task_create)

    return {
        "success": True,
        "data": task,
        "message": "Task created successfully"
    }

@router.get("/{user_id}/tasks/{id}", response_model=dict)
def get_task(
    user_id: str,
    id: int,
    current_user: str = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """
    Get a specific task by ID for the specified user.
    The user_id in the path must match the user_id from the JWT token.
    """
    # Verify that the user can only access their own tasks
    if user_id != current_user:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied: Cannot access another user's tasks"
        )

    # Get the task
    task = TaskService.get_task_by_id_and_user(session, id, current_user)

    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    return {
        "success": True,
        "data": task,
        "message": "Task retrieved successfully"
    }

@router.put("/{user_id}/tasks/{id}", response_model=dict)
def update_task(
    user_id: str,
    id: int,
    task_update: TaskUpdate,
    current_user: str = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """
    Update a specific task by ID for the specified user.
    The user_id in the path must match the user_id from the JWT token.
    """
    # Verify that the user can only update their own tasks
    if user_id != current_user:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied: Cannot update another user's tasks"
        )

    # Update the task
    updated_task = TaskService.update_task_by_id_and_user(session, id, current_user, task_update)

    if not updated_task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    return {
        "success": True,
        "data": updated_task,
        "message": "Task updated successfully"
    }

@router.delete("/{user_id}/tasks/{id}", response_model=dict)
def delete_task(
    user_id: str,
    id: int,
    current_user: str = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """
    Delete a specific task by ID for the specified user.
    The user_id in the path must match the user_id from the JWT token.
    """
    # Verify that the user can only delete their own tasks
    if user_id != current_user:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied: Cannot delete another user's tasks"
        )

    # Delete the task
    success = TaskService.delete_task_by_id_and_user(session, id, current_user)

    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    return {
        "success": True,
        "data": None,
        "message": "Task deleted successfully"
    }

@router.patch("/{user_id}/tasks/{id}/complete", response_model=dict)
def update_task_completion(
    user_id: str,
    id: int,
    completion_update: TaskCompletionUpdate,
    current_user: str = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """
    Update the completion status of a specific task by ID for the specified user.
    The user_id in the path must match the user_id from the JWT token.
    """
    # Verify that the user can only update their own tasks
    if user_id != current_user:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied: Cannot update another user's tasks"
        )

    # Update the task completion status
    updated_task = TaskService.update_task_completion_by_id_and_user(
        session, id, current_user, completion_update.completed
    )

    if not updated_task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    return {
        "success": True,
        "data": updated_task,
        "message": "Task completion status updated successfully"
    }