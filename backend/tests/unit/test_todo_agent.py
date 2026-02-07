import pytest
from unittest.mock import AsyncMock, MagicMock, patch
from backend.src.agents.todo_agent import TodoAgent


@pytest.mark.asyncio
async def test_process_message_add_task():
    """Test that process_message correctly handles add_task requests."""
    agent = TodoAgent()
    
    # Mock the adapter's methods
    with patch.object(agent.adapter, 'call_llm') as mock_call_llm, \
         patch.object(agent.adapter, 'extract_response_content') as mock_extract_content, \
         patch.object(agent.adapter, 'extract_tool_calls') as mock_extract_tool_calls:
        
        # Mock the LLM response
        mock_response = MagicMock()
        mock_call_llm.return_value = mock_response
        mock_extract_content.return_value = "I've added the task 'buy groceries' for you."
        
        # Mock tool calls
        mock_tool_call = {
            "id": "call_123",
            "function": {
                "name": "add_task",
                "arguments": '{"user_id": "user123", "title": "buy groceries", "description": "get milk and bread"}'
            },
            "type": "function"
        }
        mock_extract_tool_calls.return_value = [mock_tool_call]
        
        # Mock the execute_tool_call method
        with patch.object(agent, 'execute_tool_call') as mock_execute:
            mock_execute.return_value = {
                "success": True,
                "task_id": "task456",
                "message": "Task 'buy groceries' added successfully"
            }
            
            # Call the method
            messages = [{"role": "user", "content": "Add a task to buy groceries"}]
            result = await agent.process_message(messages, "user123")
            
            # Assertions
            assert result["response"] == "Task 'buy groceries' added successfully"
            assert len(result["tool_calls"]) == 1
            assert result["tool_calls"][0]["result"]["success"] is True


@pytest.mark.asyncio
async def test_process_message_list_tasks():
    """Test that process_message correctly handles list_tasks requests."""
    agent = TodoAgent()
    
    # Mock the adapter's methods
    with patch.object(agent.adapter, 'call_llm') as mock_call_llm, \
         patch.object(agent.adapter, 'extract_response_content') as mock_extract_content, \
         patch.object(agent.adapter, 'extract_tool_calls') as mock_extract_tool_calls:
        
        # Mock the LLM response
        mock_response = MagicMock()
        mock_call_llm.return_value = mock_response
        mock_extract_content.return_value = "Here are your tasks."
        
        # Mock tool calls
        mock_tool_call = {
            "id": "call_456",
            "function": {
                "name": "list_tasks",
                "arguments": '{"user_id": "user123"}'
            },
            "type": "function"
        }
        mock_extract_tool_calls.return_value = [mock_tool_call]
        
        # Mock the execute_tool_call method
        with patch.object(agent, 'execute_tool_call') as mock_execute:
            mock_execute.return_value = {
                "success": True,
                "tasks": [
                    {"id": "task1", "title": "Buy groceries", "status": "pending"},
                    {"id": "task2", "title": "Walk the dog", "status": "completed"}
                ],
                "count": 2
            }
            
            # Call the method
            messages = [{"role": "user", "content": "Show me my tasks"}]
            result = await agent.process_message(messages, "user123")
            
            # Assertions
            assert "2 tasks" in result["response"]
            assert len(result["tool_calls"]) == 1


@pytest.mark.asyncio
async def test_process_message_error_handling():
    """Test that process_message handles errors gracefully."""
    agent = TodoAgent()
    
    # Mock the adapter's methods to raise an exception
    with patch.object(agent.adapter, 'call_llm') as mock_call_llm:
        mock_call_llm.side_effect = Exception("LLM Error")
        
        # Call the method
        messages = [{"role": "user", "content": "Add a task to buy groceries"}]
        result = await agent.process_message(messages, "user123")
        
        # Assertions
        assert "encountered an error" in result["response"]
        assert result["tool_calls"] == []


def test_get_context_for_user():
    """Test getting context for a specific user."""
    agent = TodoAgent()
    
    # Add some context for a user
    agent.update_context("user123", {"tasks": [{"id": "task1", "title": "Test task"}]})
    
    # Get context for the user
    context = agent.get_context_for_user("user123")
    
    # Assertions
    assert "tasks" in context
    assert len(context["tasks"]) == 1
    assert context["tasks"]["task1"]["title"] == "Test task"


def test_clear_context_for_user():
    """Test clearing context for a specific user."""
    agent = TodoAgent()
    
    # Add some context for a user
    agent.update_context("user123", {"tasks": [{"id": "task1", "title": "Test task"}]})
    
    # Verify context exists
    context = agent.get_context_for_user("user123")
    assert len(context["tasks"]) == 1
    
    # Clear context for the user
    agent.clear_context_for_user("user123")
    
    # Verify context is cleared
    context = agent.get_context_for_user("user123")
    assert context == {}