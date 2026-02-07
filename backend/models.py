from sqlmodel import SQLModel, Field, create_engine, Index
from typing import Optional
from datetime import datetime
import uuid

def generate_uuid():
    return str(uuid.uuid4())

class UserBase(SQLModel):
    email: str = Field(unique=True, nullable=False, max_length=255)

class User(SQLModel, table=True):
    __table_args__ = (Index("idx_user_email", "email"),)

    id: str = Field(default_factory=generate_uuid, primary_key=True, max_length=36)
    email: str = Field(unique=True, nullable=False, max_length=255)
    password: str = Field(nullable=False)
    name: Optional[str] = Field(default=None, max_length=255)  # Added name field per spec
    is_active: bool = Field(default=True)  # Added is_active field per spec
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

class UserCreate(UserBase):
    password: str
    name: str  # Added name field per spec

class UserRead(UserBase):
    id: str
    name: Optional[str]
    is_active: bool
    created_at: datetime
    updated_at: datetime

class UserLogin(SQLModel):
    email: str
    password: str

class UserResponse(SQLModel):
    id: str
    email: str
    name: Optional[str]
    created_at: datetime
    updated_at: datetime

class Token(SQLModel):
    access_token: str
    token_type: str = "bearer"
    expires_at: datetime
    refresh_token: Optional[str] = None  # Added refresh token per spec

class TokenData(SQLModel):
    user_id: str

class TaskBase(SQLModel):
    title: str = Field(min_length=1, max_length=200)
    description: Optional[str] = Field(default=None, max_length=1000)
    status: str = Field(default="pending", regex="^(pending|in-progress|completed)$")
    priority: str = Field(default="medium", regex="^(low|medium|high)$")  # Added priority field per spec
    due_date: Optional[datetime] = Field(default=None)  # Added due_date field per spec

class Task(SQLModel, table=True):
    __table_args__ = (
        Index("idx_task_user_id", "user_id"),
        Index("idx_task_status", "status"),
        Index("idx_task_created_at", "created_at"),
        Index("idx_task_priority", "priority"),  # Added index per spec
        Index("idx_task_due_date", "due_date"),  # Added index per spec
    )

    id: str = Field(default_factory=generate_uuid, primary_key=True, max_length=36)
    title: str = Field(min_length=1, max_length=200)
    description: Optional[str] = Field(default=None, max_length=1000)
    status: str = Field(default="pending", regex="^(pending|in-progress|completed)$")
    priority: str = Field(default="medium", regex="^(low|medium|high)$")  # Added priority field per spec
    due_date: Optional[datetime] = Field(default=None)  # Added due_date field per spec
    user_id: str = Field(foreign_key="user.id", nullable=False, max_length=36)
    category_id: Optional[str] = Field(default=None, foreign_key="category.id")  # Added category_id field per spec
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

class TaskCreate(TaskBase):
    pass

class TaskRead(SQLModel):
    id: str
    title: str
    description: Optional[str]
    status: str
    priority: str  # Added priority field per spec
    due_date: Optional[datetime]  # Added due_date field per spec
    user_id: str
    category_id: Optional[str]  # Added category_id field per spec
    created_at: datetime
    updated_at: datetime

class TaskUpdate(SQLModel):
    title: Optional[str] = Field(default=None, min_length=1, max_length=200)
    description: Optional[str] = Field(default=None, max_length=1000)
    status: Optional[str] = Field(default=None, regex="^(pending|in-progress|completed)$")
    priority: Optional[str] = Field(default=None, regex="^(low|medium|high)$")  # Added priority field per spec
    due_date: Optional[datetime] = Field(default=None)  # Added due_date field per spec
    category_id: Optional[str] = Field(default=None)  # Added category_id field per spec

class TaskPatch(SQLModel):
    completed: Optional[bool] = None
    status: Optional[str] = Field(default=None, regex="^(pending|in-progress|completed)$")  # Allow status updates too


class CategoryBase(SQLModel):
    name: str = Field(min_length=1, max_length=255)
    color: str = Field(default="#000000", max_length=50)


class Category(CategoryBase, table=True):
    __table_args__ = (Index("idx_category_user_id", "user_id"),)

    id: str = Field(default_factory=generate_uuid, primary_key=True, max_length=36)
    name: str = Field(min_length=1, max_length=255)
    color: str = Field(default="#000000", max_length=50)
    user_id: str = Field(foreign_key="user.id", nullable=False, max_length=36)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)


class CategoryCreate(CategoryBase):
    pass


class CategoryRead(SQLModel):
    id: str
    name: str
    color: str
    user_id: str
    created_at: datetime
    updated_at: datetime


class CategoryUpdate(SQLModel):
    name: Optional[str] = Field(default=None, min_length=1, max_length=255)
    color: Optional[str] = Field(default=None, max_length=50)