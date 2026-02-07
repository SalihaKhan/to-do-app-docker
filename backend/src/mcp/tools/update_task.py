from sqlmodel import Session, select
from backend.models import Task
from backend.src.config.db_config import get_db_session
from typing import Dict, Any
from datetime import datetime


async def update_task(
    user_id: str, 
    task_id: str, 
    title: str = None, 
    description: str = None, 
    status: str = None, 
    priority: str = None, 
    due_date: str = None
) -> Dict[str, Any]:
    """
    MCP tool to update a task's details.
    
    Args:
        user_id: The ID of the user
        task_id: The ID of the task to update
        title: New title for the task (optional)
        description: New description for the task (optional)
        status: New status for the task (optional)
        priority: New priority for the task (optional)
        due_date: New due date for the task in ISO format (optional)
    
    Returns:
        Dictionary with result of the operation
    """
    try:
        # Create a new database session
        session = get_db_session()
        
        # Validate that the user_id and task_id are not empty
        if not user_id:
            return {
                "success": False,
                "error": "user_id is required"
            }
        
        if not task_id:
            return {
                "success": False,
                "error": "task_id is required"
            }
        
        # Find the task by ID and user_id to ensure the user owns the task
        statement = select(Task).where(Task.id == task_id, Task.user_id == user_id)
        task = session.exec(statement).first()
        
        if not task:
            return {
                "success": False,
                "error": "Task not found or does not belong to user"
            }
        
        # Update the task properties if provided
        if title is not None:
            task.title = title
        if description is not None:
            task.description = description
        if status is not None:
            # Validate status
            valid_statuses = ["pending", "in-progress", "completed"]
            if status in valid_statuses:
                task.status = status
        if priority is not None:
            # Validate priority
            valid_priorities = ["low", "medium", "high"]
            if priority in valid_priorities:
                task.priority = priority
        if due_date is not None:
            # Parse due_date
            try:
                parsed_due_date = datetime.fromisoformat(due_date.replace('Z', '+00:00'))
                task.due_date = parsed_due_date
            except ValueError:
                return {
                    "success": False,
                    "error": "Invalid due_date format. Use ISO format."
                }
        
        # Update the updated_at timestamp
        task.updated_at = datetime.utcnow()
        
        # Commit the changes to the database
        session.add(task)
        session.commit()
        session.refresh(task)
        
        # Close the session
        session.close()
        
        # Return success result
        return {
            "success": True,
            "task_id": task.id,
            "message": f"Task '{task.title}' updated successfully"
        }
        
    except Exception as e:
        # Handle any errors
        session.rollback()
        session.close()
        return {
            "success": False,
            "error": str(e)
        }