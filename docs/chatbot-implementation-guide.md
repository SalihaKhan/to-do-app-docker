# AI-Powered Todo Chatbot Implementation Guide

## Overview
This guide provides implementation details for the AI-powered Todo Chatbot flow. It covers the code structure and implementation approach for each step in the flow.

## Flow Implementation

### 1. API Endpoint: POST /api/{user_id}/chat

```python
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from typing import Optional
import uuid
from datetime import datetime

router = APIRouter()

class ChatRequest(BaseModel):
    message: str

@router.post("/api/{user_id}/chat")
async def chat_endpoint(
    user_id: str,
    request: ChatRequest,
    db_session: Session = Depends(get_db_session)
):
    """
    Main endpoint for the chatbot API
    """
    try:
        # Verify user exists and is authorized
        user = await verify_user(user_id, db_session)
        if not user:
            raise HTTPException(status_code=401, detail="Unauthorized")
        
        # Execute the chat flow
        response = await execute_chat_flow(user_id, request.message, db_session)
        
        return {"response": response}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Chat processing error: {str(e)}")
```

### 2. Load Conversation from DB

```python
from sqlmodel import Session, select
from models.conversation import Conversation, Message

async def load_conversation(user_id: str, db_session: Session) -> Conversation:
    """
    Load the current conversation for the user from the database
    """
    # Find or create a conversation for this user
    statement = select(Conversation).where(Conversation.user_id == user_id)
    conversation = db_session.exec(statement).first()
    
    if not conversation:
        # Create a new conversation if none exists
        conversation = Conversation(
            id=str(uuid.uuid4()),
            user_id=user_id,
            created_at=datetime.utcnow()
        )
        db_session.add(conversation)
        db_session.commit()
        db_session.refresh(conversation)
    
    return conversation

async def load_messages(conversation_id: str, db_session: Session) -> list[Message]:
    """
    Load all messages in the conversation
    """
    statement = select(Message).where(
        Message.conversation_id == conversation_id
    ).order_by(Message.created_at.asc())
    
    messages = db_session.exec(statement).all()
    return messages
```

### 3. Append New User Message

```python
async def append_user_message(
    conversation_id: str, 
    user_message: str, 
    db_session: Session
) -> Message:
    """
    Append the user's message to the conversation
    """
    user_msg = Message(
        id=str(uuid.uuid4()),
        conversation_id=conversation_id,
        content=user_message,
        sender="user",
        created_at=datetime.utcnow()
    )
    
    db_session.add(user_msg)
    db_session.commit()
    db_session.refresh(user_msg)
    
    return user_msg
```

### 4. Run AI Agent (Cohere)

```python
import cohere
from config.settings import COHERE_API_KEY
from skills.natural_language_intent import NaturalLanguageToTaskIntent

class CohereAgent:
    def __init__(self):
        self.client = cohere.Client(COHERE_API_KEY)
        self.intent_detector = NaturalLanguageToTaskIntent()
    
    async def process_message(
        self, 
        user_message: str, 
        conversation_history: list[dict]
    ) -> dict:
        """
        Process the user message using Cohere AI
        """
        # Format conversation history for Cohere
        formatted_history = self.format_conversation_for_cohere(conversation_history)
        
        # Detect intent from user message
        intent_result = self.intent_detector.detect_intent(user_message)
        
        # Prepare tools for Cohere
        tools = self.get_available_tools()
        
        # Call Cohere API
        response = self.client.chat(
            message=user_message,
            chat_history=formatted_history,
            tools=tools,
            force_single_step=False,
            model="command-r-plus",
            temperature=0.3
        )
        
        return {
            "text": response.text,
            "tool_calls": response.tool_calls if hasattr(response, 'tool_calls') else [],
            "intent": intent_result
        }
    
    def format_conversation_for_cohere(self, history: list[dict]) -> list[dict]:
        """
        Format conversation history for Cohere API
        """
        formatted = []
        for msg in history:
            formatted.append({
                "role": "USER" if msg["sender"] == "user" else "CHATBOT",
                "message": msg["content"]
            })
        return formatted
    
    def get_available_tools(self) -> list[dict]:
        """
        Return the available MCP tools in Cohere format
        """
        return [
            {
                "name": "add_task",
                "description": "Add a new task to the user's todo list",
                "parameter_definitions": {
                    "user_id": {
                        "description": "The ID of the user",
                        "type": "str",
                        "required": True
                    },
                    "title": {
                        "description": "The title of the task",
                        "type": "str",
                        "required": True
                    },
                    "description": {
                        "description": "The description of the task",
                        "type": "str",
                        "required": False
                    }
                }
            },
            {
                "name": "list_tasks",
                "description": "List the user's tasks",
                "parameter_definitions": {
                    "user_id": {
                        "description": "The ID of the user",
                        "type": "str",
                        "required": True
                    },
                    "status": {
                        "description": "Filter tasks by status",
                        "type": "str",
                        "required": False,
                        "enum": ["all", "pending", "completed"]
                    }
                }
            },
            {
                "name": "complete_task",
                "description": "Mark a task as completed",
                "parameter_definitions": {
                    "user_id": {
                        "description": "The ID of the user",
                        "type": "str",
                        "required": True
                    },
                    "task_id": {
                        "description": "The ID of the task to complete",
                        "type": "int",
                        "required": True
                    }
                }
            },
            {
                "name": "delete_task",
                "description": "Delete a task",
                "parameter_definitions": {
                    "user_id": {
                        "description": "The ID of the user",
                        "type": "str",
                        "required": True
                    },
                    "task_id": {
                        "description": "The ID of the task to delete",
                        "type": "int",
                        "required": True
                    }
                }
            },
            {
                "name": "update_task",
                "description": "Update a task",
                "parameter_definitions": {
                    "user_id": {
                        "description": "The ID of the user",
                        "type": "str",
                        "required": True
                    },
                    "task_id": {
                        "description": "The ID of the task to update",
                        "type": "int",
                        "required": True
                    },
                    "title": {
                        "description": "New title for the task",
                        "type": "str",
                        "required": False
                    },
                    "description": {
                        "description": "New description for the task",
                        "type": "str",
                        "required": False
                    }
                }
            }
        ]

# Initialize the agent
cohere_agent = CohereAgent()
```

### 5. Agent Decides MCP Tool

```python
async def execute_chat_flow(user_id: str, user_message: str, db_session: Session) -> str:
    """
    Execute the complete chat flow
    """
    # Step 1: Load conversation
    conversation = await load_conversation(user_id, db_session)
    messages = await load_messages(conversation.id, db_session)
    
    # Step 2: Format conversation history for the agent
    conversation_history = [
        {
            "sender": msg.sender,
            "content": msg.content,
            "timestamp": msg.created_at.isoformat()
        }
        for msg in messages
    ]
    
    # Step 3: Append new user message
    await append_user_message(conversation.id, user_message, db_session)
    
    # Step 4: Run AI agent
    agent_response = await cohere_agent.process_message(
        user_message, 
        conversation_history
    )
    
    # Step 5: Process tool calls if any
    if agent_response["tool_calls"]:
        tool_results = []
        for tool_call in agent_response["tool_calls"]:
            result = await execute_mcp_tool(tool_call, db_session)
            tool_results.append(result)
        
        # Process the tool results and generate final response
        final_response = await process_tool_results(agent_response, tool_results)
    else:
        # If no tool calls, use the agent's text response
        final_response = agent_response["text"]
    
    # Step 8: Store assistant message
    await store_assistant_message(conversation.id, final_response, db_session)
    
    return final_response
```

### 6. MCP Tool Executes DB Operation

```python
from mcp_tools import add_task, list_tasks, complete_task, delete_task, update_task

async def execute_mcp_tool(tool_call: dict, db_session: Session) -> dict:
    """
    Execute the appropriate MCP tool based on the tool call
    """
    tool_name = tool_call.get("name")
    parameters = tool_call.get("parameters", {})
    
    # Ensure user_id is included in parameters
    parameters["user_id"] = parameters.get("user_id")
    
    try:
        if tool_name == "add_task":
            result = await add_task(**parameters)
        elif tool_name == "list_tasks":
            result = await list_tasks(**parameters)
        elif tool_name == "complete_task":
            result = await complete_task(**parameters)
        elif tool_name == "delete_task":
            result = await delete_task(**parameters)
        elif tool_name == "update_task":
            result = await update_task(**parameters)
        else:
            raise ValueError(f"Unknown tool: {tool_name}")
        
        return {
            "tool_name": tool_name,
            "result": result,
            "success": True
        }
    except Exception as e:
        return {
            "tool_name": tool_name,
            "error": str(e),
            "success": False
        }
```

### 7. Tool Returns Structured Result

The MCP tools return structured results as defined in the tools specification:
- `add_task`: `{"task_id": 123, "status": "created", "title": "Task title"}`
- `list_tasks`: `[{"id": 123, "title": "Task title", "completed": false}]`
- `complete_task`: `{"task_id": 123, "status": "completed", "title": "Task title"}`
- `delete_task`: `{"task_id": 123, "status": "deleted", "title": "Task title"}`
- `update_task`: `{"task_id": 123, "status": "updated", "title": "Updated title"}`

### 8. Agent Formats Confirmation

```python
from skills.response_formatting import TaskResponseFormattingSkill

async def process_tool_results(agent_response: dict, tool_results: list[dict]) -> str:
    """
    Process tool results and format a response using the response formatting skill
    """
    formatting_skill = TaskResponseFormattingSkill()
    
    # Process each tool result
    processed_results = []
    for result in tool_results:
        if result["success"]:
            formatted_result = formatting_skill.format_success(result["result"])
            processed_results.append(formatted_result)
        else:
            formatted_result = formatting_skill.format_error(result["error"])
            processed_results.append(formatted_result)
    
    # Combine the agent's text with the processed tool results
    if processed_results:
        combined_response = agent_response["text"] + "\n\n" + "\n".join(processed_results)
    else:
        combined_response = agent_response["text"]
    
    return combined_response
```

### 9. Store Assistant Message

```python
async def store_assistant_message(
    conversation_id: str, 
    assistant_response: str, 
    db_session: Session
) -> Message:
    """
    Store the assistant's response in the conversation
    """
    assistant_msg = Message(
        id=str(uuid.uuid4()),
        conversation_id=conversation_id,
        content=assistant_response,
        sender="assistant",
        created_at=datetime.utcnow()
    )
    
    db_session.add(assistant_msg)
    db_session.commit()
    db_session.refresh(assistant_msg)
    
    return assistant_msg
```

### 10. Return Response to Frontend

The response is returned in step 1 as part of the API endpoint:
```python
return {"response": response}
```

## Models

### Conversation Model
```python
from sqlmodel import SQLModel, Field
from datetime import datetime

class Conversation(SQLModel, table=True):
    id: str = Field(primary_key=True)
    user_id: str
    created_at: datetime
    updated_at: datetime = Field(default_factory=datetime.utcnow)
```

### Message Model
```python
from sqlmodel import SQLModel, Field
from datetime import datetime

class Message(SQLModel, table=True):
    id: str = Field(primary_key=True)
    conversation_id: str = Field(foreign_key="conversation.id")
    content: str
    sender: str  # "user" or "assistant"
    created_at: datetime = Field(default_factory=datetime.utcnow)
```

## Error Handling

```python
async def execute_chat_flow(user_id: str, user_message: str, db_session: Session) -> str:
    """
    Execute the complete chat flow with error handling
    """
    try:
        # Step 1: Load conversation
        conversation = await load_conversation(user_id, db_session)
        messages = await load_messages(conversation.id, db_session)
        
        # Step 2: Format conversation history for the agent
        conversation_history = [
            {
                "sender": msg.sender,
                "content": msg.content,
                "timestamp": msg.created_at.isoformat()
            }
            for msg in messages
        ]
        
        # Step 3: Append new user message
        await append_user_message(conversation.id, user_message, db_session)
        
        # Step 4: Run AI agent
        agent_response = await cohere_agent.process_message(
            user_message, 
            conversation_history
        )
        
        # Step 5: Process tool calls if any
        if agent_response["tool_calls"]:
            tool_results = []
            for tool_call in agent_response["tool_calls"]:
                result = await execute_mcp_tool(tool_call, db_session)
                tool_results.append(result)
            
            # Process the tool results and generate final response
            final_response = await process_tool_results(agent_response, tool_results)
        else:
            # If no tool calls, use the agent's text response
            final_response = agent_response["text"]
        
        # Step 8: Store assistant message
        await store_assistant_message(conversation.id, final_response, db_session)
        
        return final_response
    except Exception as e:
        # Log the error
        print(f"Error in chat flow: {str(e)}")
        
        # Return a user-friendly error message
        error_msg = "I'm having trouble processing your request right now. Please try again."
        await store_assistant_message(conversation.id, error_msg, db_session)
        return error_msg
```

## Security Considerations

1. **User Authentication**: Verify user identity before processing requests
2. **Data Isolation**: Ensure users can only access their own data
3. **Input Validation**: Validate all inputs before processing
4. **Rate Limiting**: Implement rate limiting to prevent abuse
5. **Error Handling**: Don't expose internal errors to users