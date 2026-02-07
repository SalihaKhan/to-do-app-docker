# AI-Powered Todo Chatbot Flow Documentation

## Overview
This document describes the complete flow of the AI-powered Todo Chatbot, from receiving a user request to returning a response. The system follows a stateless, secure, and deterministic approach to handle natural language task management requests.

## Flow Diagram
```
User Message
   ↓
POST /api/{user_id}/chat
   ↓
Load conversation from DB
   ↓
Append new user message
   ↓
Run AI Agent (Cohere)
   ↓
Agent decides MCP tool
   ↓
MCP tool executes DB operation
   ↓
Tool returns structured result
   ↓
Agent formats confirmation
   ↓
Store assistant message
   ↓
Return response to frontend
```

## Detailed Flow Description

### 1. User Message
The flow begins when a user submits a natural language command through the chatbot UI. This could be anything from "Add a task to buy groceries" to "Show me my completed tasks".

### 2. POST /api/{user_id}/chat
The frontend sends a POST request to the backend endpoint:
- **Endpoint**: `/api/{user_id}/chat`
- **Method**: POST
- **Headers**: Authorization token for user verification
- **Body**: JSON object containing the user's message
```json
{
  "message": "Add a task to buy groceries"
}
```

### 3. Load Conversation from DB
The backend loads the conversation history from the database:
- Retrieves the conversation record for the user
- Loads all previous messages in the conversation
- Ensures conversation context is maintained across requests
- Uses the user_id from the URL to ensure proper authorization

### 4. Append New User Message
The system adds the new user message to the conversation history:
- Creates a new message record with the user's input
- Associates the message with the current conversation
- Sets the sender as "user" and records the timestamp
- Prepares the complete conversation context for the AI agent

### 5. Run AI Agent (Cohere)
The system invokes the AI agent powered by Cohere:
- Passes the complete conversation history to the agent
- The agent uses the NaturalLanguageToTaskIntent skill to understand the user's request
- The agent analyzes the natural language input to determine the appropriate action
- Uses the Cohere API to process the request and generate a response

### 6. Agent Decides MCP Tool
Based on the intent identified in the previous step, the agent selects the appropriate MCP tool:
- **Add task intent** → `add_task` tool
- **List tasks intent** → `list_tasks` tool
- **Complete task intent** → `complete_task` tool
- **Delete task intent** → `delete_task` tool
- **Update task intent** → `update_task` tool

The agent prepares the tool call with the necessary parameters extracted from the user's request.

### 7. MCP Tool Executes DB Operation
The selected MCP tool executes the appropriate database operation:
- Validates the user_id and task_id (where applicable)
- Performs the requested operation on the tasks table
- Maintains data integrity and proper authorization
- Returns a structured result of the operation

### 8. Tool Returns Structured Result
The MCP tool returns a standardized response:
```json
{
  "task_id": 123,
  "status": "created",
  "title": "Buy groceries"
}
```
Or for list operations:
```json
[
  {
    "id": 123,
    "title": "Buy groceries",
    "completed": false
  }
]
```

### 9. Agent Formats Confirmation
The AI agent processes the tool result:
- Uses the TaskResponseFormattingSkill to convert raw data into user-friendly text
- Creates a natural language response that confirms the action taken
- Ensures the response matches the tone and style of the chatbot
- Maintains consistency in messaging

### 10. Store Assistant Message
The system stores the assistant's response in the database:
- Creates a new message record with the AI's response
- Associates the message with the current conversation
- Sets the sender as "assistant" and records the timestamp
- Ensures conversation history is preserved for future context

### 11. Return Response to Frontend
The backend returns the final response to the frontend:
- Sends a JSON response containing the AI's message
- Includes any relevant metadata for the UI to display
- Updates the UI with the new message in the chat interface
```json
{
  "response": "I've added the task 'Buy groceries' to your list."
}
```

## Security Considerations

### User Authentication
- Each request verifies the user's authentication token
- The user_id in the URL must match the authenticated user
- All operations are scoped to the authenticated user

### Data Isolation
- Users can only access their own tasks
- MCP tools validate user_id for every operation
- Conversation history is isolated by user

### Input Validation
- All user inputs are validated before processing
- Malicious inputs are sanitized to prevent injection attacks
- Tool parameters are validated before database operations

## Statelessness

### No In-Memory State
- The system does not maintain any session state in memory
- Each request loads the necessary context from the database
- The system can be restarted without losing conversation state

### Database as Single Source of Truth
- All conversation history is stored in the database
- Task data is retrieved from and stored to the database
- The system relies on database transactions for consistency

## Error Handling

### Tool Failures
- If an MCP tool fails, the error is caught and formatted appropriately
- The user receives a friendly error message without technical details
- Errors are logged for debugging purposes

### AI Service Unavailability
- If the Cohere API is unavailable, the system returns a graceful error
- The user is notified that the service is temporarily unavailable
- Retry mechanisms may be implemented for transient failures

## Performance Considerations

### Response Time
- The system aims for sub-second response times
- Database queries are optimized with proper indexing
- The Cohere API is called asynchronously to prevent blocking

### Scalability
- The stateless design allows for horizontal scaling
- Database connections are managed efficiently
- The system can handle multiple concurrent users

## Monitoring and Logging

### Request Tracking
- Each step in the flow is logged for monitoring purposes
- Performance metrics are collected for optimization
- Error rates are monitored to detect issues early

### Audit Trail
- All user actions are recorded in the conversation history
- Task modifications are tracked with timestamps
- Security events are logged for compliance purposes