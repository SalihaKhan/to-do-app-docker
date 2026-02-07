from fastapi import APIRouter, HTTPException, status, Depends, Body
from typing import Dict, Any
from models import User
from auth import get_current_user
from task_management_skill import process_task_command

router = APIRouter(tags=["Task Skill"])

@router.post("/task-command", response_model=Dict[str, Any])
def process_task_command_endpoint(
    command: str = Body(..., embed=True),
    current_user: User = Depends(get_current_user)
):
    """
    Process a natural language command for task management.

    Args:
        command: Natural language command to process
        current_user: Current authenticated user (from JWT token)

    Returns:
        Dictionary containing the result of the operation
    """
    try:
        result = process_task_command(command, current_user)
        return result
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error processing command: {str(e)}"
        )