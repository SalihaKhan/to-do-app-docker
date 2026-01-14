# Backend Development Guidelines

## Project Structure
- `routes/` - API endpoint definitions
- `models/` - SQLModel database models
- `schemas/` - Pydantic schemas for request/response validation
- `database/` - Database connection and session management
- `auth/` - Authentication and authorization logic
- `utils/` - Utility functions and helpers
- `migrations/` - Database migration scripts

## Technologies Used
- FastAPI for the web framework
- SQLModel for ORM
- Pydantic for data validation
- Uvicorn for ASGI server
- JWT for authentication

## Coding Standards

### API Development
- Use Pydantic models for request/response validation
- Implement proper HTTP status codes
- Follow RESTful API design principles
- Document endpoints with OpenAPI/Swagger

### Database Models
- Use SQLModel for defining database tables
- Implement proper relationships between models
- Use appropriate data types and constraints
- Follow naming conventions for tables and columns

### Authentication
- Implement JWT-based authentication
- Use secure password hashing (bcrypt)
- Implement proper token refresh mechanisms
- Follow security best practices

### Error Handling
- Use custom exception handlers
- Return appropriate error responses
- Log errors appropriately
- Don't expose sensitive information in error messages

### Testing
- Write unit tests for all endpoints
- Use pytest for testing framework
- Implement fixture patterns for test data
- Aim for high test coverage

## Security Practices
- Validate and sanitize all inputs
- Use parameterized queries to prevent SQL injection
- Implement rate limiting
- Use HTTPS in production
- Protect against common vulnerabilities (XSS, CSRF, etc.)