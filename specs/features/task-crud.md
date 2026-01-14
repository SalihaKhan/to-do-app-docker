# Task CRUD Feature Specification

## Overview
This specification defines the task management functionality for the Todo Web App. Users should be able to create, read, update, and delete tasks through a secure API.

## User Stories
1. As a user, I want to create new tasks so that I can keep track of my responsibilities.
2. As a user, I want to view all my tasks in a list so that I can see what I need to do.
3. As a user, I want to view details of a specific task so that I can see all relevant information.
4. As a user, I want to update my tasks so that I can modify their details as needed.
5. As a user, I want to delete tasks that are no longer needed so that I can keep my list clean.

## Acceptance Criteria

### Create Task
- User must be authenticated to create a task
- Task title is required (1-200 characters)
- Task description is optional (max 1000 characters)
- Task status defaults to "pending"
- Task is associated with the authenticated user
- Returns 201 Created with the new task data on success
- Returns 400 Bad Request with validation errors on failure
- Returns 401 Unauthorized if not authenticated

### Read Task List
- User must be authenticated to view tasks
- Returns only tasks belonging to the authenticated user
- Returns 200 OK with list of tasks on success
- Returns 401 Unauthorized if not authenticated

### Read Task Details
- User must be authenticated to view a task
- User can only view tasks they own
- Returns 200 OK with task data on success
- Returns 401 Unauthorized if not authenticated
- Returns 403 Forbidden if trying to access another user's task
- Returns 404 Not Found if task doesn't exist

### Update Task
- User must be authenticated to update a task
- User can only update tasks they own
- Task title must be 1-200 characters if provided
- Task description must be max 1000 characters if provided
- Returns 200 OK with updated task data on success
- Returns 400 Bad Request with validation errors on failure
- Returns 401 Unauthorized if not authenticated
- Returns 403 Forbidden if trying to update another user's task
- Returns 404 Not Found if task doesn't exist

### Delete Task
- User must be authenticated to delete a task
- User can only delete tasks they own
- Returns 204 No Content on success
- Returns 401 Unauthorized if not authenticated
- Returns 403 Forbidden if trying to delete another user's task
- Returns 404 Not Found if task doesn't exist

## API Endpoints
- POST /api/tasks - Create a new task
- GET /api/tasks - Get all tasks for the authenticated user
- GET /api/tasks/{id} - Get details of a specific task
- PUT /api/tasks/{id} - Update a specific task
- DELETE /api/tasks/{id} - Delete a specific task

## Data Models
```
Task:
- id: string (UUID)
- title: string (1-200 characters)
- description: string (optional, max 1000 characters)
- status: enum ("pending", "in-progress", "completed")
- created_at: datetime (ISO 8601)
- updated_at: datetime (ISO 8601)
- user_id: string (UUID of the owner)
```

## Error Responses
- 400: {"error": "Bad Request", "details": ["list of validation errors"]}
- 401: {"error": "Unauthorized"}
- 403: {"error": "Forbidden"}
- 404: {"error": "Not Found"}
- 500: {"error": "Internal Server Error"}