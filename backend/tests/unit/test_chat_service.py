import pytest
from unittest.mock import AsyncMock, MagicMock, patch, create_autospec
from sqlmodel import Session
from backend.src.services.chat_service import ChatService


def test_init_creates_agent():
    """Test that ChatService initializes with a TodoAgent."""
    service = ChatService()
    
    # Verify that the agent attribute exists and is properly initialized
    assert hasattr(service, 'agent')
    # We can't easily test the type without importing TodoAgent, so we'll just check it's not None
    assert service.agent is not None


@pytest.mark.asyncio
async def test_process_user_message_success():
    """Test successful processing of a user message."""
    service = ChatService()
    
    # Create mock session
    mock_session = create_autospec(Session)
    
    # Mock the conversation utilities
    with patch('backend.src.services.chat_service.get_or_create_conversation') as mock_get_conv, \
         patch('backend.src.services.chat_service.add_message_to_conversation') as mock_add_msg, \
         patch('backend.src.services.chat_service.get_conversation_messages') as mock_get_msgs, \
         patch('backend.src.services.chat_service.format_conversation_history') as mock_format_hist, \
         patch('backend.src.services.chat_service.update_conversation_timestamp') as mock_update_ts:
        
        # Set up mocks
        mock_conversation = MagicMock()
        mock_conversation.id = "conv123"
        mock_get_conv.return_value = mock_conversation
        mock_add_msg.return_value = MagicMock()
        mock_get_msgs.return_value = []
        mock_format_hist.return_value = []
        
        # Mock the agent's process_message method
        with patch.object(service.agent, 'process_message') as mock_process:
            mock_process.return_value = {
                "response": "Sure, I can help with that!",
                "tool_calls": []
            }
            
            # Call the method
            result = await service.process_user_message(
                session=mock_session,
                user_id="user123",
                message_content="Add a task to buy groceries"
            )
            
            # Assertions
            assert result["success"] is True
            assert result["conversation_id"] == "conv123"
            assert result["response"] == "Sure, I can help with that!"
            assert result["tool_calls"] == []
            
            # Verify the correct methods were called
            mock_get_conv.assert_called_once_with(mock_session, "user123")
            mock_add_msg.assert_called()
            mock_process.assert_called_once()


@pytest.mark.asyncio
async def test_process_user_message_with_existing_conversation():
    """Test processing a user message with an existing conversation."""
    service = ChatService()
    
    # Create mock session
    mock_session = create_autospec(Session)
    
    # Mock the conversation object
    mock_conversation = MagicMock()
    mock_conversation.id = "existing_conv"
    mock_conversation.user_id = "user123"
    
    # Mock session.get to return our conversation
    mock_session.get.return_value = mock_conversation
    
    # Mock the conversation utilities
    with patch('backend.src.services.chat_service.add_message_to_conversation') as mock_add_msg, \
         patch('backend.src.services.chat_service.get_conversation_messages') as mock_get_msgs, \
         patch('backend.src.services.chat_service.format_conversation_history') as mock_format_hist, \
         patch('backend.src.services.chat_service.update_conversation_timestamp') as mock_update_ts:
        
        # Set up mocks
        mock_add_msg.return_value = MagicMock()
        mock_get_msgs.return_value = []
        mock_format_hist.return_value = []
        
        # Mock the agent's process_message method
        with patch.object(service.agent, 'process_message') as mock_process:
            mock_process.return_value = {
                "response": "Sure, I can help with that!",
                "tool_calls": []
            }
            
            # Call the method
            result = await service.process_user_message(
                session=mock_session,
                user_id="user123",
                message_content="Add a task to buy groceries",
                conversation_id="existing_conv"
            )
            
            # Assertions
            assert result["success"] is True
            assert result["conversation_id"] == "existing_conv"
            assert result["response"] == "Sure, I can help with that!"
            assert result["tool_calls"] == []
            
            # Verify the correct methods were called
            mock_session.get.assert_called_once_with(MagicMock(), "existing_conv")  # Conversation class
            mock_add_msg.assert_called()


@pytest.mark.asyncio
async def test_process_user_message_invalid_conversation():
    """Test processing a user message with an invalid conversation."""
    service = ChatService()
    
    # Create mock session
    mock_session = create_autospec(Session)
    
    # Mock the conversation object with wrong user_id
    mock_conversation = MagicMock()
    mock_conversation.id = "other_conv"
    mock_conversation.user_id = "other_user"  # Different user
    
    # Mock session.get to return our conversation
    mock_session.get.return_value = mock_conversation
    
    # Call the method
    result = await service.process_user_message(
        session=mock_session,
        user_id="user123",
        message_content="Add a task to buy groceries",
        conversation_id="other_conv"
    )
    
    # Assertions
    assert result["success"] is False
    assert "does not belong to user" in result["error"]


@pytest.mark.asyncio
async def test_process_user_message_exception_handling():
    """Test that process_user_message handles exceptions properly."""
    service = ChatService()
    
    # Create mock session
    mock_session = create_autospec(Session)
    
    # Mock the agent's process_message method to raise an exception
    with patch.object(service.agent, 'process_message') as mock_process:
        mock_process.side_effect = Exception("Test error")
        
        # Call the method
        result = await service.process_user_message(
            session=mock_session,
            user_id="user123",
            message_content="Add a task to buy groceries"
        )
        
        # Assertions
        assert result["success"] is False
        assert "Test error" in result["error"]