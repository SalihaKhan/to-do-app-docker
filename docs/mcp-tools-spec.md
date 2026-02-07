# MCP Tools for Todo Application

This document defines the Model Context Protocol (MCP) tools for the Todo Application. Each tool is designed to be stateless, deterministic, database-backed, and secure.

## Tool: add_task

### Description
Creates a new task for the specified user.

### Properties
- **Stateless**: Does not maintain any session state between calls
- **Deterministic**: Given the same inputs, always produces the same output
- **Database-backed**: Creates a record in the tasks table
- **Secure**: Validates user_id to ensure proper authorization

### Input Parameters
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| user_id | string | Yes | Unique identifier for the user |
| title | string | Yes | Title of the task to be created |
| description | string | No | Optional description of the task |

### Output
```json
{
  "task_id": 123,
  "status": "created",
  "title": "Sample task title"
}
```

### Example Usage
```json
{
  "user_id": "user-123",
  "title": "Buy groceries",
  "description": "Milk, eggs, bread"
}
```

```json
{
  "task_id": 456,
  "status": "created",
  "title": "Buy groceries"
}
```

---

## Tool: list_tasks

### Description
Retrieves a list of tasks for the specified user based on the requested status filter.

### Properties
- **Stateless**: Does not maintain any session state between calls
- **Deterministic**: Given the same inputs, always produces the same output
- **Database-backed**: Queries the tasks table
- **Secure**: Validates user_id to ensure proper authorization

### Input Parameters
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| user_id | string | Yes | Unique identifier for the user |
| status | string | No | Filter tasks by status: "all", "pending", "completed" (defaults to "all") |

### Output
An array of task objects with the following structure:
```json
[
  {
    "id": 123,
    "title": "Sample task title",
    "completed": false
  }
]
```

### Example Usage
```json
{
  "user_id": "user-123",
  "status": "pending"
}
```

```json
[
  {
    "id": 123,
    "title": "Buy groceries",
    "completed": false
  },
  {
    "id": 124,
    "title": "Walk the dog",
    "completed": false
  }
]
```

---

## Tool: complete_task

### Description
Marks a specific task as completed for the specified user.

### Properties
- **Stateless**: Does not maintain any session state between calls
- **Deterministic**: Given the same inputs, always produces the same output
- **Database-backed**: Updates the status of a record in the tasks table
- **Secure**: Validates both user_id and task_id to ensure proper authorization

### Input Parameters
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| user_id | string | Yes | Unique identifier for the user |
| task_id | integer | Yes | Unique identifier for the task to be completed |

### Output
```json
{
  "task_id": 123,
  "status": "completed",
  "title": "Sample task title"
}
```

### Example Usage
```json
{
  "user_id": "user-123",
  "task_id": 456
}
```

```json
{
  "task_id": 456,
  "status": "completed",
  "title": "Buy groceries"
}
```

---

## Tool: delete_task

### Description
Deletes a specific task for the specified user.

### Properties
- **Stateless**: Does not maintain any session state between calls
- **Deterministic**: Given the same inputs, always produces the same output
- **Database-backed**: Removes a record from the tasks table
- **Secure**: Validates both user_id and task_id to ensure proper authorization

### Input Parameters
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| user_id | string | Yes | Unique identifier for the user |
| task_id | integer | Yes | Unique identifier for the task to be deleted |

### Output
```json
{
  "task_id": 123,
  "status": "deleted",
  "title": "Sample task title"
}
```

### Example Usage
```json
{
  "user_id": "user-123",
  "task_id": 456
}
```

```json
{
  "task_id": 456,
  "status": "deleted",
  "title": "Buy groceries"
}
```

---

## Tool: update_task

### Description
Updates the properties of a specific task for the specified user.

### Properties
- **Stateless**: Does not maintain any session state between calls
- **Deterministic**: Given the same inputs, always produces the same output
- **Database-backed**: Updates a record in the tasks table
- **Secure**: Validates both user_id and task_id to ensure proper authorization

### Input Parameters
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| user_id | string | Yes | Unique identifier for the user |
| task_id | integer | Yes | Unique identifier for the task to be updated |
| title | string | No | New title for the task |
| description | string | No | New description for the task |

### Output
```json
{
  "task_id": 123,
  "status": "updated",
  "title": "Updated task title"
}
```

### Example Usage
```json
{
  "user_id": "user-123",
  "task_id": 456,
  "title": "Updated task title"
}
```

```json
{
  "task_id": 456,
  "status": "updated",
  "title": "Updated task title"
}
```

---

## Security Considerations

1. **Authorization**: Each tool validates that the user_id matches the authenticated user
2. **Input Validation**: All inputs are validated for proper types and formats
3. **Access Control**: Users can only access their own tasks
4. **SQL Injection Prevention**: All database queries use parameterized statements
5. **Rate Limiting**: Tools should implement rate limiting to prevent abuse

## Error Handling

Each tool should return appropriate error responses in the following format:

```json
{
  "error": {
    "type": "validation_error",
    "message": "Invalid input parameters",
    "details": {
      "field": "user_id",
      "issue": "Field is required"
    }
  }
}
```

## Implementation Notes

- All tools should be implemented as HTTP endpoints in the backend
- Tools should use the existing database schema and ORM
- Authentication should be handled separately before reaching the tools
- Logging should be implemented to track tool usage
- Each tool should have associated unit tests