import asyncio
import json
from typing import Dict, Any, List
from pydantic import BaseModel
from mcp.server import Server
from mcp.types import CallToolResult, Tool, Parameter
from backend.src.mcp.tools.add_task import add_task
from backend.src.mcp.tools.list_tasks import list_tasks
from backend.src.mcp.tools.complete_task import complete_task
from backend.src.mcp.tools.delete_task import delete_task
from backend.src.mcp.tools.update_task import update_task


class MCPServer:
    def __init__(self):
        self.server = Server("todo-chatbot-agent")
        
    async def setup(self):
        """Register all tools with the MCP server"""
        # Register add_task tool
        @self.server.tool(
            "add_task",
            description="Add a new task to the user's todo list",
            parameters=[
                Parameter(name="user_id", type="string", description="The ID of the user"),
                Parameter(name="title", type="string", description="Title of the task"),
                Parameter(name="description", type="string", description="Description of the task", required=False),
            ],
        )
        async def handle_add_task(context, params):
            result = await add_task(
                user_id=params["user_id"],
                title=params["title"],
                description=params.get("description", "")
            )
            return CallToolResult(content=json.dumps(result))
        
        # Register list_tasks tool
        @self.server.tool(
            "list_tasks",
            description="List all tasks for the user",
            parameters=[
                Parameter(name="user_id", type="string", description="The ID of the user"),
            ],
        )
        async def handle_list_tasks(context, params):
            result = await list_tasks(user_id=params["user_id"])
            return CallToolResult(content=json.dumps(result))
        
        # Register complete_task tool
        @self.server.tool(
            "complete_task",
            description="Mark a task as completed",
            parameters=[
                Parameter(name="user_id", type="string", description="The ID of the user"),
                Parameter(name="task_id", type="string", description="The ID of the task to complete"),
            ],
        )
        async def handle_complete_task(context, params):
            result = await complete_task(
                user_id=params["user_id"],
                task_id=params["task_id"]
            )
            return CallToolResult(content=json.dumps(result))
        
        # Register delete_task tool
        @self.server.tool(
            "delete_task",
            description="Delete a task from the user's list",
            parameters=[
                Parameter(name="user_id", type="string", description="The ID of the user"),
                Parameter(name="task_id", type="string", description="The ID of the task to delete"),
            ],
        )
        async def handle_delete_task(context, params):
            result = await delete_task(
                user_id=params["user_id"],
                task_id=params["task_id"]
            )
            return CallToolResult(content=json.dumps(result))
        
        # Register update_task tool
        @self.server.tool(
            "update_task",
            description="Update a task's details",
            parameters=[
                Parameter(name="user_id", type="string", description="The ID of the user"),
                Parameter(name="task_id", type="string", description="The ID of the task to update"),
                Parameter(name="title", type="string", description="New title for the task", required=False),
                Parameter(name="description", type="string", description="New description for the task", required=False),
                Parameter(name="completed", type="boolean", description="Whether the task is completed", required=False),
            ],
        )
        async def handle_update_task(context, params):
            result = await update_task(
                user_id=params["user_id"],
                task_id=params["task_id"],
                title=params.get("title"),
                description=params.get("description"),
                completed=params.get("completed")
            )
            return CallToolResult(content=json.dumps(result))

    async def start(self, host: str = "localhost", port: int = 3000):
        """Start the MCP server"""
        await self.setup()
        async with self.server.serve_tcp(host, port):
            print(f"MCP Server running on {host}:{port}")
            await asyncio.Future()  # Run forever

    def get_server(self):
        """Return the server instance for integration with FastAPI"""
        return self.server