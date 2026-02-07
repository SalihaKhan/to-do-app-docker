from sqlmodel import Session, select
from backend.models import Task
from backend.src.config.db_config import get_db_session
import uuid
from typing import Dict, Any
from datetime import datetime


async def add_task(user_id: str, title: str, description: str = "", status: str = "pending",
                   priority: str = "medium", due_date: str = None) -> Dict[str, Any]:
    """
    MCP tool to add a new task to the user's todo list.

    Args:
        user_id: The ID of the user adding the task
        title: The title of the task
        description: Optional description of the task
        status: Status of the task (pending, in-progress, completed) - defaults to pending
        priority: Priority of the task (low, medium, high) - defaults to medium
        due_date: Due date of the task in ISO format (optional)

    Returns:
        Dictionary with result of the operation
    """
    try:
        # Create a new database session
        session = get_db_session()

        # Validate that the user_id is not empty
        if not user_id:
            return {
                "success": False,
                "error": "user_id is required"
            }

        # Validate that the title is not empty
        if not title:
            return {
                "success": False,
                "error": "title is required"
            }

        # Validate status
        valid_statuses = ["pending", "in-progress", "completed"]
        if status not in valid_statuses:
            status = "pending"  # default to pending if invalid

        # Validate priority
        valid_priorities = ["low", "medium", "high"]
        if priority not in valid_priorities:
            priority = "medium"  # default to medium if invalid

        # Parse due_date if provided
        parsed_due_date = None
        if due_date:
            try:
                parsed_due_date = datetime.fromisoformat(due_date.replace('Z', '+00:00'))
            except ValueError:
                return {
                    "success": False,
                    "error": "Invalid due_date format. Use ISO format."
                }

        # Create a new task
        task = Task(
            id=str(uuid.uuid4()),
            user_id=user_id,
            title=title,
            description=description,
            status=status,
            priority=priority,
            due_date=parsed_due_date
        )

        # Add the task to the database
        session.add(task)
        session.commit()
        session.refresh(task)

        # Close the session
        session.close()

        # Return success result
        return {
            "success": True,
            "task_id": task.id,
            "message": f"Task '{title}' added successfully"
        }

    except Exception as e:
        # Handle any errors
        session.rollback()
        session.close()
        return {
            "success": False,
            "error": str(e)
        }