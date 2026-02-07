# Chatbot API Documentation

## Overview

The AI Chatbot API provides natural language processing capabilities for managing todo tasks. The API integrates with the existing todo application and allows users to manage their tasks using conversational language.

## Authentication

All API endpoints require authentication using a JWT token in the Authorization header:

```
Authorization: Bearer <jwt_token>
```

## Endpoints

### POST /api/{user_id}/chat

Send a message to the chatbot and receive a response.

#### Path Parameters

- `user_id` (string): The ID of the authenticated user

#### Request Body

```json
{
  "message": "Add a task to buy groceries",
  "conversation_id": "optional_conversation_id"
}
```

- `message` (string, required): The user's message to the chatbot
- `conversation_id` (string, optional): The ID of an existing conversation. If not provided, a new conversation will be created.

#### Response

```json
{
  "conversation_id": "string",
  "response": "string",
  "tool_calls": [],
  "success": true
}
```

- `conversation_id` (string): The ID of the conversation
- `response` (string): The chatbot's response to the user
- `tool_calls` (array): Array of tool calls executed by the chatbot
- `success` (boolean): Indicates if the request was successful

#### Example Request

```bash
curl -X POST "https://your-api.com/api/user123/chat" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer your_jwt_token" \
  -d '{
    "message": "Add a task to buy groceries",
    "conversation_id": null
  }'
```

#### Example Response

```json
{
  "conversation_id": "conv456",
  "response": "Task 'buy groceries' added successfully!",
  "tool_calls": [
    {
      "tool_call_id": "call789",
      "result": {
        "success": true,
        "task_id": "task111",
        "message": "Task 'buy groceries' added successfully"
      }
    }
  ],
  "success": true
}
```

### GET /api/{user_id}/conversations

Get a list of conversation IDs for a user.

#### Path Parameters

- `user_id` (string): The ID of the authenticated user

#### Response

```json
[
  {
    "id": "string",
    "created_at": "string",
    "updated_at": "string"
  }
]
```

#### Example Request

```bash
curl -X GET "https://your-api.com/api/user123/conversations" \
  -H "Authorization: Bearer your_jwt_token"
```

### GET /api/{user_id}/conversation/{conversation_id}

Get a specific conversation with its messages.

#### Path Parameters

- `user_id` (string): The ID of the authenticated user
- `conversation_id` (string): The ID of the conversation to retrieve

#### Response

```json
{
  "conversation_id": "string",
  "user_id": "string",
  "messages": [
    {
      "id": "string",
      "role": "string",
      "content": "string",
      "created_at": "string"
    }
  ]
}
```

#### Example Request

```bash
curl -X GET "https://your-api.com/api/user123/conversation/conv456" \
  -H "Authorization: Bearer your_jwt_token"
```

## Supported Commands

The chatbot understands various natural language commands for task management:

- **Adding tasks**: "Add a task to buy groceries", "Create a task to finish report"
- **Listing tasks**: "Show my tasks", "What tasks do I have?"
- **Completing tasks**: "Mark task 'buy groceries' as complete", "Complete task 1"
- **Deleting tasks**: "Delete task 'buy groceries'", "Remove task 1"
- **Updating tasks**: "Change task 'buy groceries' to 'buy milk and bread'", "Update task 1 priority to high"

## Error Handling

The API returns appropriate HTTP status codes and error messages:

- `400 Bad Request`: Invalid request parameters
- `401 Unauthorized`: Missing or invalid authentication token
- `404 Not Found`: Resource not found
- `500 Internal Server Error`: Server-side error

## Architecture

The chatbot API follows a stateless architecture where:

1. The frontend sends user messages to the backend endpoint
2. The backend loads conversation history from the database
3. An AI agent processes the message using Cohere API
4. The agent selects appropriate MCP tools to perform task operations
5. Tools execute database operations and return structured results
6. The agent formats a response which is stored and returned to the frontend

All conversation history is stored in the database to maintain context across requests.