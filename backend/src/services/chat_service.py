import logging
from typing import Dict, Any, List
from sqlmodel import Session
from ..models.chat_models import Conversation, Message
from ..utils.conversation_utils import (
    get_or_create_conversation,
    add_message_to_conversation,
    get_conversation_messages,
    format_conversation_history,
    update_conversation_timestamp
)
from ..agents.todo_agent import TodoAgent

# Set up logging
logger = logging.getLogger(__name__)


class ChatService:
    """
    Service class to handle chat-related operations including:
    - Loading conversation history
    - Saving user and assistant messages
    - Managing conversation state
    """
    
    def __init__(self):
        self.agent = TodoAgent()
    
    async def process_user_message(
        self, 
        session: Session, 
        user_id: str, 
        message_content: str,
        conversation_id: str = None
    ) -> Dict[str, Any]:
        """
        Process a user message and return the AI response.
        
        Args:
            session: Database session
            user_id: ID of the user
            message_content: Content of the user's message
            conversation_id: Optional conversation ID (creates new if not provided)
        
        Returns:
            Dictionary with response and conversation info
        """
        try:
            logger.info(f"Processing user message for user_id: {user_id}")

            # Get or create conversation
            if conversation_id:
                # Verify conversation belongs to user
                conversation = session.get(Conversation, conversation_id)
                if not conversation or conversation.user_id != user_id:
                    logger.warning(f"Conversation {conversation_id} not found or doesn't belong to user {user_id}")
                    return {
                        "success": False,
                        "error": "Conversation not found or does not belong to user"
                    }
            else:
                conversation = get_or_create_conversation(session, user_id)
                conversation_id = conversation.id
                logger.info(f"Created new conversation {conversation_id} for user {user_id}")

            conversation_id = conversation.id

            # Add user message to conversation
            user_message = add_message_to_conversation(
                session=session,
                conversation_id=conversation_id,
                user_id=user_id,
                role="user",
                content=message_content
            )
            logger.debug(f"Added user message to conversation {conversation_id}")

            # Get full conversation history for context
            messages = get_conversation_messages(session, conversation_id)
            formatted_history = format_conversation_history(messages)
            logger.debug(f"Retrieved {len(messages)} messages from conversation {conversation_id}")

            # Process the message with the agent
            logger.debug(f"Sending message to agent for user {user_id}")
            response_data = await self.agent.process_message(formatted_history, user_id)
            logger.debug(f"Received response from agent for user {user_id}")

            # Add assistant response to conversation
            assistant_message = add_message_to_conversation(
                session=session,
                conversation_id=conversation_id,
                user_id=user_id,
                role="assistant",
                content=response_data.get("response", "")
            )
            logger.debug(f"Added assistant response to conversation {conversation_id}")

            # Update conversation timestamp
            update_conversation_timestamp(session, conversation_id)
            logger.info(f"Successfully processed message for user {user_id} in conversation {conversation_id}")

            # Return the response
            return {
                "success": True,
                "conversation_id": conversation_id,
                "response": response_data.get("response", ""),
                "tool_calls": response_data.get("tool_calls", [])
            }

        except Exception as e:
            logger.error(f"Error processing user message for user {user_id}: {str(e)}", exc_info=True)
            return {
                "success": False,
                "error": str(e)
            }
    
    def get_conversation_history(
        self, 
        session: Session, 
        user_id: str, 
        conversation_id: str
    ) -> Dict[str, Any]:
        """
        Retrieve the history of a specific conversation.
        
        Args:
            session: Database session
            user_id: ID of the user
            conversation_id: ID of the conversation to retrieve
        
        Returns:
            Dictionary with conversation history
        """
        try:
            # Verify conversation belongs to user
            conversation = session.get(Conversation, conversation_id)
            if not conversation or conversation.user_id != user_id:
                return {
                    "success": False,
                    "error": "Conversation not found or does not belong to user"
                }
            
            # Get messages for the conversation
            messages = get_conversation_messages(session, conversation_id)
            
            return {
                "success": True,
                "conversation_id": conversation_id,
                "user_id": user_id,
                "messages": [
                    {
                        "id": msg.id,
                        "role": msg.role,
                        "content": msg.content,
                        "timestamp": msg.created_at.isoformat()
                    }
                    for msg in messages
                ]
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }
    
    def create_new_conversation(self, session: Session, user_id: str) -> Dict[str, Any]:
        """
        Create a new conversation for a user.
        
        Args:
            session: Database session
            user_id: ID of the user
        
        Returns:
            Dictionary with new conversation info
        """
        try:
            conversation = get_or_create_conversation(session, user_id)
            
            return {
                "success": True,
                "conversation_id": conversation.id,
                "user_id": user_id,
                "created_at": conversation.created_at.isoformat()
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }
    
    def get_user_conversations(self, session: Session, user_id: str) -> Dict[str, Any]:
        """
        Get all conversations for a user.
        
        Args:
            session: Database session
            user_id: ID of the user
        
        Returns:
            Dictionary with list of user's conversations
        """
        try:
            from sqlmodel import select
            
            statement = (
                select(Conversation.id, Conversation.created_at, Conversation.updated_at)
                .where(Conversation.user_id == user_id)
                .order_by(Conversation.updated_at.desc())
            )
            
            conversations = session.exec(statement).all()
            
            return {
                "success": True,
                "user_id": user_id,
                "conversations": [
                    {
                        "id": conv.id,
                        "created_at": conv.created_at.isoformat(),
                        "updated_at": conv.updated_at.isoformat()
                    }
                    for conv in conversations
                ]
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }