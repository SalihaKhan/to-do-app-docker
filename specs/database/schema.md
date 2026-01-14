# Database Schema

## Overview
The database schema uses SQLModel for defining tables and relationships. All tables follow naming conventions and indexing strategies for optimal performance.

## Tables

### Users Table
```sql
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    email VARCHAR(255) UNIQUE NOT NULL,
    name VARCHAR(255) NOT NULL,
    hashed_password VARCHAR(255) NOT NULL,
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

Indexes:
- `idx_users_email`: ON users(email)

### Todos Table
```sql
CREATE TABLE todos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title VARCHAR(255) NOT NULL,
    description TEXT,
    status VARCHAR(50) DEFAULT 'pending',
    priority VARCHAR(50) DEFAULT 'medium',
    due_date TIMESTAMP,
    user_id INTEGER NOT NULL,
    category_id INTEGER,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (category_id) REFERENCES categories(id) ON DELETE SET NULL
);
```

Indexes:
- `idx_todos_user_id`: ON todos(user_id)
- `idx_todos_status`: ON todos(status)
- `idx_todos_due_date`: ON todos(due_date)
- `idx_todos_priority`: ON todos(priority)

### Categories Table
```sql
CREATE TABLE categories (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name VARCHAR(255) NOT NULL,
    color VARCHAR(50) DEFAULT '#000000',
    user_id INTEGER NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);
```

Indexes:
- `idx_categories_user_id`: ON categories(user_id)

### Sessions Table (for JWT refresh tokens)
```sql
CREATE TABLE sessions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    token_hash VARCHAR(255) NOT NULL,
    user_id INTEGER NOT NULL,
    expires_at TIMESTAMP NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);
```

Indexes:
- `idx_sessions_token_hash`: ON sessions(token_hash)
- `idx_sessions_user_id`: ON sessions(user_id)
- `idx_sessions_expires_at`: ON sessions(expires_at)

## Relationships
- Users have many Todos (one-to-many)
- Users have many Categories (one-to-many)
- Todos belong to one User (many-to-one)
- Todos belong to one Category (many-to-one, optional)
- Sessions belong to one User (many-to-one)

## Constraints
- Email uniqueness in Users table
- Foreign key constraints to maintain referential integrity
- Cascade deletion for user-related records
- Default values for status, priority, and timestamps

## Migration Strategy
Initial schema will be created using SQLModel's create_engine and create_all. Future schema changes will be handled through Alembic migrations stored in the backend/migrations directory.