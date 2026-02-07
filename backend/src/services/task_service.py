from sqlmodel import Session, select
from typing import Dict, Any, List
from backend.models import Task, User
from backend.src.config.db_config import get_db_session


class TaskService:
    """
    Service class to handle task-related operations with proper user permission checks.
    """
    
    @staticmethod
    def get_user_task(session: Session, user_id: str, task_id: str) -> Task:
        """
        Get a specific task for a user, ensuring the user owns the task.
        
        Args:
            session: Database session
            user_id: ID of the requesting user
            task_id: ID of the task to retrieve
        
        Returns:
            Task object if the user owns the task, None otherwise
        """
        statement = select(Task).where(Task.id == task_id, Task.user_id == user_id)
        task = session.exec(statement).first()
        return task
    
    @staticmethod
    def get_user_tasks(session: Session, user_id: str) -> List[Task]:
        """
        Get all tasks for a user.
        
        Args:
            session: Database session
            user_id: ID of the requesting user
        
        Returns:
            List of Task objects belonging to the user
        """
        statement = select(Task).where(Task.user_id == user_id)
        tasks = session.exec(statement).all()
        return tasks
    
    @staticmethod
    def create_task_for_user(
        session: Session, 
        user_id: str, 
        title: str, 
        description: str = None, 
        status: str = "pending", 
        priority: str = "medium", 
        due_date = None
    ) -> Task:
        """
        Create a new task for a user.
        
        Args:
            session: Database session
            user_id: ID of the requesting user
            title: Title of the task
            description: Description of the task
            status: Status of the task
            priority: Priority of the task
            due_date: Due date of the task
        
        Returns:
            Created Task object
        """
        import uuid
        from datetime import datetime
        
        # Validate inputs
        if not title:
            raise ValueError("Title is required")
        
        valid_statuses = ["pending", "in-progress", "completed"]
        if status not in valid_statuses:
            status = "pending"
        
        valid_priorities = ["low", "medium", "high"]
        if priority not in valid_priorities:
            priority = "medium"
        
        # Create the task
        task = Task(
            id=str(uuid.uuid4()),
            user_id=user_id,
            title=title,
            description=description,
            status=status,
            priority=priority,
            due_date=due_date
        )
        
        session.add(task)
        session.commit()
        session.refresh(task)
        
        return task
    
    @staticmethod
    def update_task_for_user(
        session: Session,
        user_id: str,
        task_id: str,
        title: str = None,
        description: str = None,
        status: str = None,
        priority: str = None,
        due_date = None
    ) -> Task:
        """
        Update a task for a user, ensuring the user owns the task.
        
        Args:
            session: Database session
            user_id: ID of the requesting user
            task_id: ID of the task to update
            title: New title of the task (optional)
            description: New description of the task (optional)
            status: New status of the task (optional)
            priority: New priority of the task (optional)
            due_date: New due date of the task (optional)
        
        Returns:
            Updated Task object if successful, None otherwise
        """
        from datetime import datetime
        
        # Get the task ensuring user owns it
        task = TaskService.get_user_task(session, user_id, task_id)
        if not task:
            return None
        
        # Update fields if provided
        if title is not None:
            task.title = title
        if description is not None:
            task.description = description
        if status is not None:
            valid_statuses = ["pending", "in-progress", "completed"]
            if status in valid_statuses:
                task.status = status
        if priority is not None:
            valid_priorities = ["low", "medium", "high"]
            if priority in valid_priorities:
                task.priority = priority
        if due_date is not None:
            task.due_date = due_date
        
        # Update timestamp
        task.updated_at = datetime.utcnow()
        
        session.add(task)
        session.commit()
        session.refresh(task)
        
        return task
    
    @staticmethod
    def delete_task_for_user(session: Session, user_id: str, task_id: str) -> bool:
        """
        Delete a task for a user, ensuring the user owns the task.
        
        Args:
            session: Database session
            user_id: ID of the requesting user
            task_id: ID of the task to delete
        
        Returns:
            True if deletion was successful, False otherwise
        """
        # Get the task ensuring user owns it
        task = TaskService.get_user_task(session, user_id, task_id)
        if not task:
            return False
        
        # Delete the task
        session.delete(task)
        session.commit()
        
        return True
    
    @staticmethod
    def check_user_owns_task(session: Session, user_id: str, task_id: str) -> bool:
        """
        Check if a user owns a specific task.
        
        Args:
            session: Database session
            user_id: ID of the requesting user
            task_id: ID of the task to check
        
        Returns:
            True if the user owns the task, False otherwise
        """
        task = TaskService.get_user_task(session, user_id, task_id)
        return task is not None