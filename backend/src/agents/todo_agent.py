import json
from typing import Dict, Any, List
from .cohere_adapter import CohereAdapter


class TodoAgent:
    """
    AI agent specifically designed for todo list management tasks.
    Uses Cohere API through the CohereAdapter to process natural language
    and interact with the system via MCP tools.
    """
    
    def __init__(self):
        # Initialize the Cohere adapter
        self.adapter = CohereAdapter()

        # Context management
        self.context = {}

        # Define the tools available to the agent
        self.tools = [
            {
                "type": "function",
                "function": {
                    "name": "add_task",
                    "description": "Add a new task to the user's todo list",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "user_id": {
                                "type": "string",
                                "description": "The ID of the user"
                            },
                            "title": {
                                "type": "string",
                                "description": "Title of the task"
                            },
                            "description": {
                                "type": "string",
                                "description": "Description of the task"
                            },
                            "status": {
                                "type": "string",
                                "description": "Status of the task (pending, in-progress, completed)",
                                "enum": ["pending", "in-progress", "completed"]
                            },
                            "priority": {
                                "type": "string",
                                "description": "Priority of the task (low, medium, high)",
                                "enum": ["low", "medium", "high"]
                            },
                            "due_date": {
                                "type": "string",
                                "description": "Due date of the task in ISO format (optional)"
                            }
                        },
                        "required": ["user_id", "title"]
                    }
                }
            },
            {
                "type": "function",
                "function": {
                    "name": "list_tasks",
                    "description": "List all tasks for the user",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "user_id": {
                                "type": "string",
                                "description": "The ID of the user"
                            }
                        },
                        "required": ["user_id"]
                    }
                }
            },
            {
                "type": "function",
                "function": {
                    "name": "complete_task",
                    "description": "Mark a task as completed",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "user_id": {
                                "type": "string",
                                "description": "The ID of the user"
                            },
                            "task_id": {
                                "type": "string",
                                "description": "The ID of the task to complete"
                            }
                        },
                        "required": ["user_id", "task_id"]
                    }
                }
            },
            {
                "type": "function",
                "function": {
                    "name": "delete_task",
                    "description": "Delete a task from the user's list",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "user_id": {
                                "type": "string",
                                "description": "The ID of the user"
                            },
                            "task_id": {
                                "type": "string",
                                "description": "The ID of the task to delete"
                            }
                        },
                        "required": ["user_id", "task_id"]
                    }
                }
            },
            {
                "type": "function",
                "function": {
                    "name": "update_task",
                    "description": "Update a task's details",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "user_id": {
                                "type": "string",
                                "description": "The ID of the user"
                            },
                            "task_id": {
                                "type": "string",
                                "description": "The ID of the task to update"
                            },
                            "title": {
                                "type": "string",
                                "description": "New title for the task"
                            },
                            "description": {
                                "type": "string",
                                "description": "New description for the task"
                            },
                            "status": {
                                "type": "string",
                                "description": "New status for the task",
                                "enum": ["pending", "in-progress", "completed"]
                            },
                            "priority": {
                                "type": "string",
                                "description": "New priority for the task",
                                "enum": ["low", "medium", "high"]
                            },
                            "due_date": {
                                "type": "string",
                                "description": "New due date for the task in ISO format"
                            }
                        },
                        "required": ["user_id", "task_id"]
                    }
                }
            }
        ]

    def update_context(self, user_id: str, task_info: Dict[str, Any] = None):
        """
        Update the context with relevant information for the user.

        Args:
            user_id: The ID of the user
            task_info: Information about tasks that can be referenced later
        """
        if user_id not in self.context:
            self.context[user_id] = {}

        if task_info:
            # Update task information in context
            if "tasks" not in self.context[user_id]:
                self.context[user_id]["tasks"] = {}

            # Add or update task details
            for task in task_info.get("tasks", []):
                self.context[user_id]["tasks"][task["id"]] = task

    def get_context_for_user(self, user_id: str) -> Dict[str, Any]:
        """
        Get the context for a specific user.

        Args:
            user_id: The ID of the user

        Returns:
            Context dictionary for the user
        """
        return self.context.get(user_id, {})

    def clear_context_for_user(self, user_id: str):
        """
        Clear the context for a specific user.

        Args:
            user_id: The ID of the user
        """
        if user_id in self.context:
            del self.context[user_id]

    async def process_message(self, messages: List[Dict[str, str]], user_id: str) -> Dict[str, Any]:
        """
        Process a message from the user and return an appropriate response.

        Args:
            messages: List of messages in the conversation so far
            user_id: The ID of the user interacting with the agent

        Returns:
            Dictionary containing the response and any tool calls executed
        """
        try:
            # Get user context for enhanced conversation
            user_context = self.get_context_for_user(user_id)

            # Add system message to guide the agent's behavior
            system_message_content = (
                "You are a helpful AI assistant that manages a user's todo list. "
                "Use the provided tools to add, list, complete, delete, or update tasks. "
                "Always be friendly and confirm actions taken. "
                "If the user wants to list tasks, use the list_tasks tool. "
                "If the user wants to add a task, use the add_task tool. "
                "If the user wants to complete a task, use the complete_task tool. "
                "If the user wants to delete a task, use the delete_task tool. "
                "If the user wants to update a task, use the update_task tool. "
                "Be concise in your responses but provide helpful information. "
                "Always use the provided user_id when calling tools. "
            )

            # Add context information to the system message if available
            if user_context and "tasks" in user_context:
                task_list = user_context["tasks"]
                if task_list:
                    system_message_content += (
                        f"The user has the following tasks: "
                        f"{', '.join([f'{task.get('title', 'Untitled')} (ID: {tid})' for tid, task in task_list.items()])}. "
                        f"When the user refers to a task without specifying an ID, try to match based on the title. "
                    )

            system_message = {
                "role": "system",
                "content": system_message_content
            }

            # Prepend system message to the conversation
            full_messages = [system_message] + messages

            # Call the LLM with tools
            response = self.adapter.call_llm(full_messages, self.tools)

            # Extract the response content
            response_content = self.adapter.extract_response_content(response)

            # Extract any tool calls
            tool_calls = self.adapter.extract_tool_calls(response)

            # Execute tool calls if any
            tool_results = []
            if tool_calls:
                for tool_call in tool_calls:
                    # Execute the tool call
                    result = await self.execute_tool_call(tool_call, user_id)
                    tool_results.append({
                        "tool_call_id": tool_call["id"],
                        "result": result
                    })

                    # Update the response content based on tool result
                    if result.get("success"):
                        # If it was an add_task, update the response to confirm
                        if tool_call["function"]["name"] == "add_task":
                            response_content = result.get("message", "Task added successfully!")
                        elif tool_call["function"]["name"] == "list_tasks":
                            task_count = result.get("count", 0)
                            response_content = f"You have {task_count} tasks. I've retrieved your task list."

                            # Update context with the latest task information
                            if result.get("success") and "tasks" in result:
                                self.update_context(user_id, {"tasks": result["tasks"]})

                        elif tool_call["function"]["name"] == "complete_task":
                            response_content = "Task marked as completed!"
                        elif tool_call["function"]["name"] == "delete_task":
                            response_content = "Task deleted successfully!"
                        elif tool_call["function"]["name"] == "update_task":
                            response_content = "Task updated successfully!"

            return {
                "response": response_content,
                "tool_calls": tool_results
            }

        except Exception as e:
            # Handle any errors in processing
            return {
                "response": f"Sorry, I encountered an error processing your request: {str(e)}",
                "tool_calls": [],
                "error": str(e)
            }
    
    async def execute_tool_call(self, tool_call: Dict[str, Any], user_id: str) -> Dict[str, Any]:
        """
        Execute a tool call based on its name and arguments.
        
        Args:
            tool_call: The tool call to execute
            user_id: The user ID to inject into the call if not provided
        
        Returns:
            Result of the tool call
        """
        import importlib
        
        # Get the function name and arguments
        function_name = tool_call["function"]["name"]
        arguments = json.loads(tool_call["function"]["arguments"])
        
        # Ensure user_id is in the arguments
        if "user_id" not in arguments:
            arguments["user_id"] = user_id
        
        # Import and call the appropriate tool function
        try:
            # Import the tool module dynamically
            module = importlib.import_module(f"backend.src.mcp.tools.{function_name}")
            tool_func = getattr(module, function_name)
            
            # Call the tool function with the arguments
            result = await tool_func(**arguments)
            return result
        except ImportError:
            return {
                "success": False,
                "error": f"Tool {function_name} not found"
            }
        except Exception as e:
            return {
                "success": False,
                "error": f"Error executing {function_name}: {str(e)}"
            }