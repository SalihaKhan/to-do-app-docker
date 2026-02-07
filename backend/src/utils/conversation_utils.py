from datetime import datetime
from typing import List, Optional
from sqlmodel import Session, select
from ..models.chat_models import Conversation, Message


def get_or_create_conversation(session: Session, user_id: str) -> Conversation:
    """
    Get an existing conversation for the user or create a new one if none exists.
    """
    # Try to find the most recent conversation for the user
    statement = (
        select(Conversation)
        .where(Conversation.user_id == user_id)
        .order_by(Conversation.updated_at.desc())
    )
    conversation = session.exec(statement).first()
    
    if not conversation:
        # Create a new conversation if none exists
        conversation = Conversation(user_id=user_id)
        session.add(conversation)
        session.commit()
        session.refresh(conversation)
    
    return conversation


def add_message_to_conversation(
    session: Session, 
    conversation_id: str, 
    user_id: str, 
    role: str, 
    content: str
) -> Message:
    """
    Add a message to a conversation.
    """
    message = Message(
        conversation_id=conversation_id,
        user_id=user_id,
        role=role,
        content=content
    )
    session.add(message)
    session.commit()
    session.refresh(message)
    return message


def get_conversation_messages(
    session: Session, 
    conversation_id: str, 
    limit: Optional[int] = 50
) -> List[Message]:
    """
    Retrieve messages from a conversation, ordered by creation time.
    """
    statement = (
        select(Message)
        .where(Message.conversation_id == conversation_id)
        .order_by(Message.created_at.asc())
    )
    
    if limit:
        statement = statement.limit(limit)
    
    messages = session.exec(statement).all()
    return messages


def format_conversation_history(messages: List[Message]) -> List[dict]:
    """
    Format conversation messages for use with the LLM.
    """
    formatted_messages = []
    for msg in messages:
        formatted_messages.append({
            "role": msg.role,
            "content": msg.content
        })
    return formatted_messages


def update_conversation_timestamp(session: Session, conversation_id: str):
    """
    Update the updated_at timestamp for a conversation.
    """
    conversation = session.get(Conversation, conversation_id)
    if conversation:
        conversation.updated_at = datetime.utcnow()
        session.add(conversation)
        session.commit()


def create_new_conversation(session: Session, user_id: str) -> Conversation:
    """
    Create a new conversation for a user.
    """
    conversation = Conversation(user_id=user_id)
    session.add(conversation)
    session.commit()
    session.refresh(conversation)
    return conversation