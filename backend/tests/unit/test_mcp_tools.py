import pytest
from unittest.mock import MagicMock, patch, create_autospec
from sqlmodel import Session
from backend.src.mcp.tools.add_task import add_task
from backend.src.mcp.tools.list_tasks import list_tasks


@pytest.mark.asyncio
async def test_add_task_success():
    """Test successful addition of a task."""
    # Create mock session
    mock_session = create_autospec(Session)
    
    # Mock the Task model
    with patch('backend.src.mcp.tools.add_task.Task') as mock_task_class:
        mock_task_instance = MagicMock()
        mock_task_instance.id = "task123"
        mock_task_instance.title = "Test task"
        mock_task_class.return_value = mock_task_instance
        
        # Call the function
        result = await add_task(
            user_id="user123",
            title="Test task",
            description="Test description"
        )
        
        # Assertions
        assert result["success"] is True
        assert result["task_id"] == "task123"
        assert "added successfully" in result["message"]
        
        # Verify the session methods were called
        mock_session.add.assert_called_once_with(mock_task_instance)
        mock_session.commit.assert_called_once()
        mock_session.refresh.assert_called_once_with(mock_task_instance)


@pytest.mark.asyncio
async def test_add_task_missing_user_id():
    """Test add_task with missing user_id."""
    # Call the function
    result = await add_task(
        user_id="",  # Empty user_id
        title="Test task",
        description="Test description"
    )
    
    # Assertions
    assert result["success"] is False
    assert "user_id is required" in result["error"]


@pytest.mark.asyncio
async def test_add_task_missing_title():
    """Test add_task with missing title."""
    # Call the function
    result = await add_task(
        user_id="user123",
        title="",  # Empty title
        description="Test description"
    )
    
    # Assertions
    assert result["success"] is False
    assert "title is required" in result["error"]


@pytest.mark.asyncio
async def test_add_task_exception_handling():
    """Test add_task exception handling."""
    # Create mock session
    mock_session = create_autospec(Session)
    mock_session.add.side_effect = Exception("Database error")
    
    # Call the function
    result = await add_task(
        user_id="user123",
        title="Test task",
        description="Test description"
    )
    
    # Assertions
    assert result["success"] is False
    assert "Database error" in result["error"]
    
    # Verify rollback was called
    mock_session.rollback.assert_called_once()


@pytest.mark.asyncio
async def test_list_tasks_success():
    """Test successful listing of tasks."""
    # Create mock session
    mock_session = create_autospec(Session)
    
    # Mock task objects
    mock_task1 = MagicMock()
    mock_task1.id = "task1"
    mock_task1.title = "Task 1"
    mock_task1.description = "Description 1"
    mock_task1.status = "pending"
    mock_task1.priority = "medium"
    mock_task1.due_date = None
    mock_task1.created_at = MagicMock()
    mock_task1.created_at.isoformat.return_value = "2023-01-01T00:00:00"
    mock_task1.updated_at = MagicMock()
    mock_task1.updated_at.isoformat.return_value = "2023-01-01T00:00:00"
    
    mock_task2 = MagicMock()
    mock_task2.id = "task2"
    mock_task2.title = "Task 2"
    mock_task2.description = "Description 2"
    mock_task2.status = "completed"
    mock_task2.priority = "high"
    mock_task2.due_date = MagicMock()
    mock_task2.due_date.isoformat.return_value = "2023-12-31T00:00:00"
    mock_task2.created_at = MagicMock()
    mock_task2.created_at.isoformat.return_value = "2023-01-02T00:00:00"
    mock_task2.updated_at = MagicMock()
    mock_task2.updated_at.isoformat.return_value = "2023-01-02T00:00:00"
    
    mock_exec_result = MagicMock()
    mock_exec_result.all.return_value = [mock_task1, mock_task2]
    mock_session.exec.return_value = mock_exec_result
    
    # Call the function
    result = await list_tasks(user_id="user123")
    
    # Assertions
    assert result["success"] is True
    assert result["count"] == 2
    assert len(result["tasks"]) == 2
    
    # Check the first task
    first_task = result["tasks"][0]
    assert first_task["id"] == "task1"
    assert first_task["title"] == "Task 1"
    assert first_task["status"] == "pending"
    assert first_task["priority"] == "medium"
    
    # Check the second task
    second_task = result["tasks"][1]
    assert second_task["id"] == "task2"
    assert second_task["title"] == "Task 2"
    assert second_task["status"] == "completed"
    assert second_task["priority"] == "high"


@pytest.mark.asyncio
async def test_list_tasks_missing_user_id():
    """Test list_tasks with missing user_id."""
    # Call the function
    result = await list_tasks(user_id="")
    
    # Assertions
    assert result["success"] is False
    assert "user_id is required" in result["error"]


@pytest.mark.asyncio
async def test_list_tasks_exception_handling():
    """Test list_tasks exception handling."""
    # Create mock session
    mock_session = create_autospec(Session)
    mock_session.exec.side_effect = Exception("Database error")
    
    # Call the function
    result = await list_tasks(user_id="user123")
    
    # Assertions
    assert result["success"] is False
    assert "Database error" in result["error"]
    
    # Verify rollback was called
    mock_session.rollback.assert_called_once()