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
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

class UserCreate(UserBase):
    password: str

class UserRead(UserBase):
    id: str
    created_at: datetime
    updated_at: datetime

class UserLogin(SQLModel):
    email: str
    password: str

class UserResponse(SQLModel):
    id: str
    email: str
    created_at: datetime
    updated_at: datetime

class Token(SQLModel):
    access_token: str
    token_type: str = "bearer"
    expires_at: datetime

class TokenData(SQLModel):
    user_id: str

class TaskBase(SQLModel):
    title: str = Field(min_length=1, max_length=200)
    description: Optional[str] = Field(default=None, max_length=1000)
    status: str = Field(default="pending", regex="^(pending|in-progress|completed)$")

class Task(SQLModel, table=True):
    __table_args__ = (
        Index("idx_task_user_id", "user_id"),
        Index("idx_task_status", "status"),
        Index("idx_task_created_at", "created_at"),
    )

    id: str = Field(default_factory=generate_uuid, primary_key=True, max_length=36)
    title: str = Field(min_length=1, max_length=200)
    description: Optional[str] = Field(default=None, max_length=1000)
    status: str = Field(default="pending", regex="^(pending|in-progress|completed)$")
    user_id: str = Field(foreign_key="user.id", nullable=False, max_length=36)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

class TaskCreate(TaskBase):
    pass

class TaskRead(SQLModel):
    id: str
    title: str
    description: Optional[str]
    status: str
    user_id: str
    created_at: datetime
    updated_at: datetime

class TaskUpdate(SQLModel):
    title: Optional[str] = Field(default=None, min_length=1, max_length=200)
    description: Optional[str] = Field(default=None, max_length=1000)
    status: Optional[str] = Field(default=None, regex="^(pending|in-progress|completed)$")

class TaskPatch(SQLModel):
    completed: Optional[bool] = None