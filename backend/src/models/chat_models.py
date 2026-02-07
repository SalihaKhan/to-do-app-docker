from sqlmodel import SQLModel, Field, Relationship
from datetime import datetime
from typing import TYPE_CHECKING, Optional
import uuid

if TYPE_CHECKING:
    from backend.src.models.todo import User  # Adjust import based on your existing user model


class ConversationBase(SQLModel):
    user_id: str = Field(index=True)  # Assuming user_id is a string from auth system
    created_at: Optional[datetime] = Field(default_factory=datetime.utcnow)
    updated_at: Optional[datetime] = Field(default_factory=datetime.utcnow)


class Conversation(ConversationBase, table=True):
    __tablename__ = "conversations"

    id: str = Field(default_factory=lambda: str(uuid.uuid4()), primary_key=True)
    user_id: str = Field(foreign_key="user.id", index=True)  # Adjust foreign key based on your user table name

    # Relationship to messages
    messages: list["Message"] = Relationship(back_populates="conversation")


class MessageBase(SQLModel):
    conversation_id: str = Field(foreign_key="conversations.id", index=True)
    user_id: str  # Store user_id separately for each message for consistency
    role: str = Field(regex="^(user|assistant)$")  # Either 'user' or 'assistant'
    content: str = Field(min_length=1)
    created_at: Optional[datetime] = Field(default_factory=datetime.utcnow)


class Message(MessageBase, table=True):
    __tablename__ = "messages"

    id: str = Field(default_factory=lambda: str(uuid.uuid4()), primary_key=True)
    conversation_id: str = Field(foreign_key="conversations.id", index=True)
    user_id: str = Field(index=True)
    role: str = Field(regex="^(user|assistant)$")  # Either 'user' or 'assistant'
    content: str = Field(min_length=1)
    created_at: Optional[datetime] = Field(default_factory=datetime.utcnow)

    # Relationship to conversation
    conversation: Conversation = Relationship(back_populates="messages")