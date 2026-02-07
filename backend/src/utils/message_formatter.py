from typing import List, Dict, Any
from backend.src.models.chat_models import Message


def format_messages_for_llm(messages: List[Message]) -> List[Dict[str, str]]:
    """
    Format messages for use with the LLM.
    
    Args:
        messages: List of Message objects from the database
    
    Returns:
        List of dictionaries formatted for the LLM
    """
    formatted_messages = []
    for msg in messages:
        formatted_messages.append({
            "role": msg.role,
            "content": msg.content
        })
    return formatted_messages


def format_assistant_response(response: str, tool_calls: List[Dict[str, Any]] = None) -> Dict[str, Any]:
    """
    Format an assistant response with optional tool calls.
    
    Args:
        response: The assistant's response text
        tool_calls: Optional list of tool calls that were executed
    
    Returns:
        Dictionary with formatted response
    """
    formatted_response = {
        "role": "assistant",
        "content": response
    }
    
    if tool_calls:
        formatted_response["tool_calls"] = tool_calls
        
    return formatted_response


def format_system_prompt_with_context(
    base_prompt: str, 
    user_context: Dict[str, Any] = None,
    task_list: List[Dict[str, Any]] = None
) -> str:
    """
    Format a system prompt with user context and task information.
    
    Args:
        base_prompt: The base system prompt
        user_context: Context information for the user
        task_list: List of tasks to include in context
    
    Returns:
        Formatted system prompt string
    """
    prompt_parts = [base_prompt]
    
    if user_context:
        # Add any relevant user context to the prompt
        if "preferences" in user_context:
            prompt_parts.append(f"User preferences: {user_context['preferences']}")
    
    if task_list:
        # Add task information to the prompt
        task_titles = [f"'{task.get('title', 'Untitled')}' (ID: {task.get('id')})" for task in task_list]
        prompt_parts.append(f"Current tasks: {', '.join(task_titles)}")
    
    return " ".join(prompt_parts)


def extract_task_reference(text: str, task_list: List[Dict[str, Any]]) -> str:
    """
    Extract a task reference from text by matching against known tasks.
    
    Args:
        text: Text that may contain a task reference
        task_list: List of known tasks to match against
    
    Returns:
        Task ID if a match is found, otherwise None
    """
    text_lower = text.lower()
    
    # Look for exact title matches first
    for task in task_list:
        title = task.get("title", "").lower()
        if title in text_lower:
            return task.get("id")
    
    # Look for partial matches
    for task in task_list:
        title = task.get("title", "").lower()
        if title.split()[0] in text_lower or title.replace(" ", "") in text_lower.replace(" ", ""):
            return task.get("id")
    
    return None


def format_task_list_for_user(tasks: List[Dict[str, Any]]) -> str:
    """
    Format a list of tasks for user display.
    
    Args:
        tasks: List of task dictionaries
    
    Returns:
        Formatted string representation of the task list
    """
    if not tasks:
        return "You have no tasks."
    
    task_strings = []
    for i, task in enumerate(tasks, 1):
        status_icon = "✓" if task.get("status") == "completed" else "○"
        priority = task.get("priority", "medium").upper()
        due_date = f" (Due: {task.get('due_date')})" if task.get('due_date') else ""
        
        task_strings.append(
            f"{i}. {status_icon} [{priority}] {task.get('title', 'Untitled')}{due_date}"
        )
    
    return "Your tasks:\n" + "\n".join(task_strings)