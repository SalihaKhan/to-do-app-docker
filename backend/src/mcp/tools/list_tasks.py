from sqlmodel import Session, select
from backend.models import Task
from backend.src.config.db_config import get_db_session
from typing import Dict, Any, List
from datetime import datetime


async def list_tasks(user_id: str) -> Dict[str, Any]:
    """
    MCP tool to list all tasks for the user.

    Args:
        user_id: The ID of the user whose tasks to list

    Returns:
        Dictionary with the list of tasks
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

        # Query tasks for the specific user
        statement = select(Task).where(Task.user_id == user_id)
        tasks = session.exec(statement).all()

        # Convert tasks to a list of dictionaries
        tasks_list = []
        for task in tasks:
            task_dict = {
                "id": task.id,
                "title": task.title,
                "description": task.description,
                "status": task.status,
                "priority": task.priority,
                "due_date": task.due_date.isoformat() if task.due_date else None,
                "created_at": task.created_at.isoformat() if task.created_at else None,
                "updated_at": task.updated_at.isoformat() if task.updated_at else None
            }
            tasks_list.append(task_dict)

        # Close the session
        session.close()

        # Return success result with tasks
        return {
            "success": True,
            "tasks": tasks_list,
            "count": len(tasks_list)
        }

    except Exception as e:
        # Handle any errors
        session.rollback()
        session.close()
        return {
            "success": False,
            "error": str(e)
        }