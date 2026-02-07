from fastapi import APIRouter, HTTPException, status, Depends, Body
from typing import Dict, Any
from mcp_adapter import mcp_task_adapter
from auth import get_current_user

router = APIRouter(prefix="/mcp", tags=["MCP"])

@router.post("/execute-task-skill", response_model=Dict[str, Any])
async def execute_task_skill(
    command: str = Body(..., embed=True),
    user_token: str = Body(..., embed=True)
):
    """
    Execute a task management command through the MCP interface.
    
    Args:
        command: Natural language command to execute
        user_token: JWT token for user authentication
    
    Returns:
        Dictionary containing the result of the operation
    """
    try:
        result = await mcp_task_adapter.execute_skill(command, user_token)
        return result
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error executing task skill: {str(e)}"
        )

@router.get("/tool-definition", response_model=Dict[str, Any])
async def get_tool_definition():
    """
    Get the tool definition for MCP registration.
    
    Returns:
        Dictionary containing the tool definition
    """
    return mcp_task_adapter.get_tool_definition()