from sqlmodel import SQLModel, Field, create_engine, Index
from typing import Optional
from datetime import datetime
import uuid

def generate_uuid():
    return str(uuid.uuid4())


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