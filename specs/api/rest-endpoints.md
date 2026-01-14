# REST API Endpoints

## Base URL
All API endpoints are prefixed with `/api/v1`

## Authentication
Most endpoints require authentication via JWT token in the Authorization header:
```
Authorization: Bearer <jwt_token>
```

## Endpoints

### Authentication
- `POST /auth/register` - Register a new user
  - Request: `{email: string, password: string, name: string}`
  - Response: `{access_token: string, refresh_token: string, user: User}`

- `POST /auth/login` - Login existing user
  - Request: `{email: string, password: string}`
  - Response: `{access_token: string, refresh_token: string, user: User}`

- `POST /auth/logout` - Logout user
  - Response: `{message: string}`

- `POST /auth/refresh` - Refresh access token
  - Request: `{refresh_token: string}`
  - Response: `{access_token: string}`

### Users
- `GET /users/me` - Get current user info
  - Response: `{id: int, email: string, name: string, created_at: datetime}`

- `PUT /users/me` - Update current user info
  - Request: `{name?: string, email?: string}`
  - Response: `{id: int, email: string, name: string, updated_at: datetime}`

### Todos
- `GET /todos` - Get all todos for current user
  - Query params: `limit: int`, `offset: int`, `status: string`
  - Response: `{todos: [Todo], total: int}`

- `POST /todos` - Create a new todo
  - Request: `{title: string, description?: string, status: string, priority: string, due_date?: datetime}`
  - Response: `{id: int, title: string, description: string, status: string, priority: string, due_date: datetime, created_at: datetime, updated_at: datetime}`

- `GET /todos/{id}` - Get a specific todo
  - Response: `{id: int, title: string, description: string, status: string, priority: string, due_date: datetime, created_at: datetime, updated_at: datetime}`

- `PUT /todos/{id}` - Update a specific todo
  - Request: `{title?: string, description?: string, status?: string, priority?: string, due_date?: datetime}`
  - Response: `{id: int, title: string, description: string, status: string, priority: string, due_date: datetime, updated_at: datetime}`

- `DELETE /todos/{id}` - Delete a specific todo
  - Response: `{message: string}`

### Categories
- `GET /categories` - Get all categories for current user
  - Response: `{categories: [Category]}`

- `POST /categories` - Create a new category
  - Request: `{name: string, color: string}`
  - Response: `{id: int, name: string, color: string, created_at: datetime}`

- `PUT /categories/{id}` - Update a specific category
  - Request: `{name?: string, color?: string}`
  - Response: `{id: int, name: string, color: string, updated_at: datetime}`

- `DELETE /categories/{id}` - Delete a specific category
  - Response: `{message: string}`

## Error Responses
All error responses follow the format:
```json
{
  "detail": "Error message"
}
```

Common HTTP status codes:
- 200: Success
- 201: Created
- 400: Bad Request
- 401: Unauthorized
- 403: Forbidden
- 404: Not Found
- 422: Validation Error
- 500: Internal Server Error