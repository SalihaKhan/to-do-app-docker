from sqlmodel import Session, select
from backend.models import Task
from backend.src.config.db_config import get_db_session
from typing import Dict, Any


async def complete_task(user_id: str, task_id: str) -> Dict[str, Any]:
    """
    MCP tool to mark a task as completed.
    
    Args:
        user_id: The ID of the user
        task_id: The ID of the task to mark as completed
    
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
        
        # Update the task status to completed
        # Note: The original model uses a 'status' field, not 'completed'
        task.status = "completed"
        
        # Update the updated_at timestamp
        from datetime import datetime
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
            "message": f"Task '{task.title}' marked as completed"
        }
        
    except Exception as e:
        # Handle any errors
        session.rollback()
        session.close()
        return {
            "success": False,
            "error": str(e)
        }