from sqlmodel import Session, select, update
from typing import List, Optional
from datetime import datetime
from src.models.task_model import Task, TaskCreate, TaskUpdate, TaskRead

class TaskService:
    """
    Service class for handling task-related business logic
    """

    @staticmethod
    def get_tasks_by_user_id(
        session: Session,
        user_id: str,
        completed: Optional[bool] = None,
        limit: Optional[int] = None,
        offset: Optional[int] = None
    ) -> List[TaskRead]:
        """
        Get all tasks for a specific user with optional filters
        """
        query = select(Task).where(Task.user_id == user_id)

        if completed is not None:
            query = query.where(Task.completed == completed)

        if limit is not None:
            query = query.limit(limit)

        if offset is not None:
            query = query.offset(offset)

        tasks = session.exec(query).all()
        return [TaskRead.model_validate(task) for task in tasks]

    @staticmethod
    def get_task_by_id_and_user(session: Session, task_id: int, user_id: str) -> Optional[TaskRead]:
        """
        Get a specific task by ID for a specific user
        """
        statement = select(Task).where(Task.id == task_id, Task.user_id == user_id)
        task = session.exec(statement).first()
        if task:
            return TaskRead.model_validate(task)
        return None

    @staticmethod
    def create_task(session: Session, user_id: str, task_create: TaskCreate) -> TaskRead:
        """
        Create a new task for a user
        """
        task = Task(
            title=task_create.title,
            description=task_create.description,
            user_id=user_id,
            completed=False  # Default to not completed
        )
        session.add(task)
        session.commit()
        session.refresh(task)
        return TaskRead.model_validate(task)

    @staticmethod
    def update_task_by_id_and_user(
        session: Session,
        task_id: int,
        user_id: str,
        task_update: TaskUpdate
    ) -> Optional[TaskRead]:
        """
        Update a specific task by ID for a specific user
        """
        # First, get the existing task to ensure it exists and belongs to the user
        statement = select(Task).where(Task.id == task_id, Task.user_id == user_id)
        task = session.exec(statement).first()

        if not task:
            return None

        # Update only the fields that are provided in the update request
        if task_update.title is not None:
            task.title = task_update.title
        if task_update.description is not None:
            task.description = task_update.description
        if task_update.completed is not None:
            task.completed = task_update.completed

        # Update the timestamp
        task.updated_at = datetime.utcnow()

        session.add(task)
        session.commit()
        session.refresh(task)
        return TaskRead.model_validate(task)

    @staticmethod
    def delete_task_by_id_and_user(session: Session, task_id: int, user_id: str) -> bool:
        """
        Delete a specific task by ID for a specific user
        """
        statement = select(Task).where(Task.id == task_id, Task.user_id == user_id)
        task = session.exec(statement).first()

        if not task:
            return False

        session.delete(task)
        session.commit()
        return True

    @staticmethod
    def update_task_completion_by_id_and_user(
        session: Session,
        task_id: int,
        user_id: str,
        completed: bool
    ) -> Optional[TaskRead]:
        """
        Update the completion status of a specific task by ID for a specific user
        """
        # First, get the existing task to ensure it exists and belongs to the user
        statement = select(Task).where(Task.id == task_id, Task.user_id == user_id)
        task = session.exec(statement).first()

        if not task:
            return None

        # Update the completion status
        task.completed = completed
        task.updated_at = datetime.utcnow()

        session.add(task)
        session.commit()
        session.refresh(task)
        return TaskRead.model_validate(task)