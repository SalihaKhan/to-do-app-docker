import logging
from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from sqlmodel import Session
from typing import Dict, Any, List
from ...config.db_config import get_session
from ...services.chat_service import ChatService
from pydantic import BaseModel
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
import auth  # Import the auth module from the main backend directory


# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

router = APIRouter(prefix="/chat", tags=["chat"])

class ChatRequest(BaseModel):
    message: str
    conversation_id: str = None  # Optional, will create new if not provided


@router.post("/{user_id}")
async def chat_endpoint(
    user_id: str,
    request: ChatRequest,
    background_tasks: BackgroundTasks,
    current_user: auth.User = Depends(auth.get_current_user),  # Require authentication
    session: Session = Depends(get_session)
) -> Dict[str, Any]:
    """
    Main chat endpoint that handles user messages and returns AI responses.

    This endpoint:
    1. Loads conversation history from DB
    2. Stores user message
    3. Builds agent message context
    4. Runs agent with MCP tools
    5. Executes tool calls
    6. Stores assistant response
    7. Returns response + tool_calls
    """
    try:
        logger.info(f"Processing chat request for user_id: {user_id}")

        # Validate user_id
        if not user_id:
            logger.warning("Missing user_id in chat request")
            raise HTTPException(status_code=400, detail="user_id is required")

        # Verify that the user_id in the URL matches the authenticated user
        if str(current_user.id) != user_id:
            logger.warning(f"User {current_user.id} attempted to access chat for user {user_id}")
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Access denied: Cannot access another user's chat"
            )

        # Validate message
        if not request.message.strip():
            logger.warning(f"Empty message received for user_id: {user_id}")
            raise HTTPException(status_code=400, detail="Message cannot be empty")

        # Create chat service instance
        chat_service = ChatService()

        # Process the user message
        result = await chat_service.process_user_message(
            session=session,
            user_id=user_id,
            message_content=request.message,
            conversation_id=request.conversation_id
        )

        if not result["success"]:
            logger.error(f"Chat service error for user_id {user_id}: {result.get('error', 'Unknown error')}")
            raise HTTPException(status_code=400, detail=result.get("error", "Unknown error"))

        logger.info(f"Successfully processed chat request for user_id: {user_id}")

        # Return the response along with any tool calls that were executed
        return {
            "conversation_id": result["conversation_id"],
            "response": result["response"],
            "tool_calls": result["tool_calls"],
            "success": True
        }

    except HTTPException as e:
        logger.warning(f"HTTP exception in chat endpoint for user_id {user_id}: {e.detail}")
        # Re-raise HTTP exceptions as-is
        raise
    except Exception as e:
        # Log the error (in production, use proper logging)
        logger.error(f"Unexpected error in chat endpoint for user_id {user_id}: {str(e)}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


@router.get("/{user_id}/conversations")
async def get_user_conversations(
    user_id: str,
    current_user: auth.User = Depends(auth.get_current_user),  # Require authentication
    session: Session = Depends(get_session)
) -> List[Dict[str, Any]]:
    """
    Get a list of conversation IDs for a user.
    """
    try:
        logger.info(f"Getting conversations for user_id: {user_id}")

        # Verify that the user_id in the URL matches the authenticated user
        if str(current_user.id) != user_id:
            logger.warning(f"User {current_user.id} attempted to access conversations for user {user_id}")
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Access denied: Cannot access another user's conversations"
            )

        chat_service = ChatService()
        result = chat_service.get_user_conversations(session, user_id)

        if not result["success"]:
            logger.error(f"Error getting conversations for user_id {user_id}: {result.get('error', 'Unknown error')}")
            raise HTTPException(status_code=400, detail=result.get("error", "Unknown error"))

        logger.info(f"Successfully retrieved {len(result['conversations'])} conversations for user_id: {user_id}")
        return result["conversations"]
    except HTTPException as e:
        logger.warning(f"HTTP exception getting conversations for user_id {user_id}: {e.detail}")
        raise
    except Exception as e:
        logger.error(f"Unexpected error getting conversations for user_id {user_id}: {str(e)}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


@router.get("/{user_id}/conversation/{conversation_id}")
async def get_conversation(
    user_id: str,
    conversation_id: str,
    current_user: auth.User = Depends(auth.get_current_user),  # Require authentication
    session: Session = Depends(get_session)
) -> Dict[str, Any]:
    """
    Get a specific conversation with its messages.
    """
    try:
        logger.info(f"Getting conversation {conversation_id} for user_id: {user_id}")

        # Verify that the user_id in the URL matches the authenticated user
        if str(current_user.id) != user_id:
            logger.warning(f"User {current_user.id} attempted to access conversation {conversation_id} for user {user_id}")
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Access denied: Cannot access another user's conversation"
            )

        chat_service = ChatService()
        result = chat_service.get_conversation_history(
            session=session,
            user_id=user_id,
            conversation_id=conversation_id
        )

        if not result["success"]:
            logger.error(f"Error getting conversation {conversation_id} for user_id {user_id}: {result.get('error', 'Conversation not found')}")
            raise HTTPException(status_code=404, detail=result.get("error", "Conversation not found"))

        logger.info(f"Successfully retrieved conversation {conversation_id} for user_id: {user_id}")
        return {
            "conversation_id": result["conversation_id"],
            "user_id": result["user_id"],
            "messages": result["messages"]
        }
    except HTTPException as e:
        logger.warning(f"HTTP exception getting conversation {conversation_id} for user_id {user_id}: {e.detail}")
        raise
    except Exception as e:
        logger.error(f"Unexpected error getting conversation {conversation_id} for user_id {user_id}: {str(e)}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")