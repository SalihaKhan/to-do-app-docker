"""
MCP (Model Context Protocol) Adapter for Task Management Skill
This module provides an interface between the task management skill and MCP tools.
"""

from typing import Dict, Any, Optional
from task_management_skill import process_task_command
from auth import get_current_user_from_token
from fastapi import HTTPException, status


class MCPTaskAdapter:
    """
    Adapter class that provides an interface between MCP tools and the task management skill.
    This allows the task management functionality to be accessed through MCP protocols.
    """
    
    def __init__(self):
        # In a real implementation, this would connect to actual MCP services
        # For now, we'll simulate the connection
        self.is_connected = True
    
    async def execute_skill(self, command: str, user_token: Optional[str] = None) -> Dict[str, Any]:
        """
        Executes a task management command through the MCP interface.
        
        Args:
            command: Natural language command to execute
            user_token: JWT token for user authentication (if available)
        
        Returns:
            Dictionary containing the result of the operation
        """
        if not self.is_connected:
            raise Exception("MCP adapter is not connected")
        
        # In a real implementation, this would authenticate using the user_token
        # For now, we'll simulate getting a current user
        # This is a simplified simulation - in a real implementation, 
        # the user would be extracted from the token
        if not user_token:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="User token is required for MCP task operations"
            )
        
        # Simulate getting the current user from the token
        # In a real implementation, this would decode the JWT and fetch user info
        try:
            current_user = get_current_user_from_token(user_token)
        except Exception:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid user token"
            )
        
        # Process the command using the existing task management skill
        result = process_task_command(command, current_user)
        
        return result
    
    def get_tool_definition(self) -> Dict[str, Any]:
        """
        Returns the tool definition for MCP registration.
        This describes the task management skill to the MCP system.
        """
        return {
            "name": "task_management_skill",
            "description": "Handles creation, listing, updating, completion, and deletion of todo tasks using natural language commands",
            "parameters": {
                "type": "object",
                "properties": {
                    "command": {
                        "type": "string",
                        "description": "Natural language command for task management (e.g., 'Add a task to buy groceries')"
                    }
                },
                "required": ["command"]
            }
        }


# Global instance of the MCP adapter
mcp_task_adapter = MCPTaskAdapter()


def get_mcp_task_adapter() -> MCPTaskAdapter:
    """
    Returns the global instance of the MCP task adapter.
    """
    return mcp_task_adapter