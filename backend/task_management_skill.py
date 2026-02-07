"""
Task Management Skill Implementation
Handles creation, listing, updating, completion, and deletion of todo tasks using the existing API.
"""

from typing import Dict, List, Optional
from datetime import datetime
from models import TaskCreate, TaskUpdate, Task
from routes.tasks import router
from auth import get_current_user, get_current_user_from_token
from db import engine
from sqlmodel import Session, select
from fastapi import HTTPException, status


class TaskManagementSkill:
    """
    Implements the task management skill that handles natural language commands
    for creating, listing, updating, completing, and deleting todo tasks.
    """
    
    def __init__(self, current_user):
        self.current_user = current_user
    
    def create_task(self, title: str, description: Optional[str] = None, 
                    priority: str = "medium", due_date: Optional[datetime] = None) -> Dict:
        """
        Creates a new task with the provided details.
        
        Args:
            title: The title of the task
            description: Optional description of the task
            priority: Priority level (low, medium, high) - defaults to medium
            due_date: Optional due date for the task
        
        Returns:
            Dictionary containing the created task details
        """
        with Session(engine) as session:
            # Validate priority
            if priority not in ["low", "medium", "high"]:
                priority = "medium"
            
            # Create new task
            db_task = Task(
                title=title,
                description=description,
                status="pending",  # New tasks start as pending
                priority=priority,
                due_date=due_date,
                user_id=self.current_user.id
            )
            
            session.add(db_task)
            session.commit()
            session.refresh(db_task)
            
            return {
                "id": db_task.id,
                "title": db_task.title,
                "description": db_task.description,
                "status": db_task.status,
                "priority": db_task.priority,
                "due_date": db_task.due_date,
                "user_id": db_task.user_id,
                "created_at": db_task.created_at,
                "updated_at": db_task.updated_at
            }
    
    def list_tasks(self, status_filter: Optional[str] = None) -> List[Dict]:
        """
        Lists all tasks for the current user, optionally filtered by status.
        
        Args:
            status_filter: Optional status to filter tasks (pending, in-progress, completed)
        
        Returns:
            List of task dictionaries
        """
        with Session(engine) as session:
            query = select(Task).where(Task.user_id == self.current_user.id)
            
            if status_filter:
                query = query.where(Task.status == status_filter)
            
            tasks = session.exec(query).all()
            
            return [
                {
                    "id": task.id,
                    "title": task.title,
                    "description": task.description,
                    "status": task.status,
                    "priority": task.priority,
                    "due_date": task.due_date,
                    "user_id": task.user_id,
                    "created_at": task.created_at,
                    "updated_at": task.updated_at
                }
                for task in tasks
            ]
    
    def update_task(self, task_id: str, title: Optional[str] = None, 
                    description: Optional[str] = None, status: Optional[str] = None,
                    priority: Optional[str] = None, due_date: Optional[datetime] = None) -> Dict:
        """
        Updates an existing task with the provided details.
        
        Args:
            task_id: ID of the task to update
            title: New title for the task
            description: New description for the task
            status: New status for the task
            priority: New priority for the task
            due_date: New due date for the task
        
        Returns:
            Dictionary containing the updated task details
        """
        with Session(engine) as session:
            # Get the task
            task = session.exec(
                select(Task).where(Task.id == task_id).where(Task.user_id == self.current_user.id)
            ).first()
            
            if not task:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="Task not found"
                )
            
            # Prepare update data
            update_data = {}
            if title is not None:
                update_data["title"] = title
            if description is not None:
                update_data["description"] = description
            if status is not None:
                update_data["status"] = status
            if priority is not None:
                update_data["priority"] = priority
            if due_date is not None:
                update_data["due_date"] = due_date
            
            # Update the task fields
            for field, value in update_data.items():
                setattr(task, field, value)
            
            session.add(task)
            session.commit()
            session.refresh(task)
            
            return {
                "id": task.id,
                "title": task.title,
                "description": task.description,
                "status": task.status,
                "priority": task.priority,
                "due_date": task.due_date,
                "user_id": task.user_id,
                "created_at": task.created_at,
                "updated_at": task.updated_at
            }
    
    def complete_task(self, task_id: str) -> Dict:
        """
        Marks a task as completed.
        
        Args:
            task_id: ID of the task to mark as completed
        
        Returns:
            Dictionary containing the updated task details
        """
        return self.update_task(task_id, status="completed")
    
    def delete_task(self, task_id: str) -> bool:
        """
        Deletes a task.
        
        Args:
            task_id: ID of the task to delete
        
        Returns:
            True if the task was deleted successfully
        """
        with Session(engine) as session:
            # Get the task
            task = session.exec(
                select(Task).where(Task.id == task_id).where(Task.user_id == self.current_user.id)
            ).first()
            
            if not task:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="Task not found"
                )
            
            session.delete(task)
            session.commit()
            
            return True


def process_task_command(command: str, current_user) -> Dict:
    """
    Processes a natural language command and executes the appropriate task management action.
    
    Args:
        command: Natural language command to process
        current_user: Current authenticated user
    
    Returns:
        Dictionary containing the result of the operation
    """
    skill = TaskManagementSkill(current_user)
    command_lower = command.lower().strip()
    
    # Parse the command to determine the action
    if any(word in command_lower for word in ["add", "create", "new", "make"]):
        # Extract task title (everything after keywords)
        title_start = float('inf')
        for word in ["add", "create", "new", "make"]:
            pos = command_lower.find(word)
            if pos != -1:
                title_start = min(title_start, pos)
        
        if title_start != float('inf'):
            # Find the start of the actual task title
            title_pos = command_lower.find(" ", title_start) + 1
            title = command[title_pos:].strip()
            
            if title:
                result = skill.create_task(title=title)
                return {
                    "action": "create",
                    "success": True,
                    "message": f"✅ Task '{result['title']}' has been added to your list.",
                    "task": result
                }
            else:
                return {
                    "action": "create",
                    "success": False,
                    "message": "❌ Could not determine the task title. Please specify what task you'd like to add."
                }
    
    elif any(word in command_lower for word in ["list", "show", "view", "see"]):
        # Check if there's a status filter
        status_filter = None
        if "completed" in command_lower:
            status_filter = "completed"
        elif "pending" in command_lower:
            status_filter = "pending"
        elif "in progress" in command_lower or "in-progress" in command_lower:
            status_filter = "in-progress"
        
        tasks = skill.list_tasks(status_filter)
        
        if tasks:
            task_titles = [f"- {task['title']}" for task in tasks]
            status_text = f" ({status_filter})" if status_filter else ""
            return {
                "action": "list",
                "success": True,
                "message": f"📋 Here are your tasks{status_text}:\n" + "\n".join(task_titles),
                "tasks": tasks
            }
        else:
            status_text = f" that are {status_filter}" if status_filter else ""
            return {
                "action": "list",
                "success": True,
                "message": f"✅ You have no tasks{status_text}.",
                "tasks": []
            }
    
    elif any(word in command_lower for word in ["complete", "done", "finish", "completed"]):
        # This would require identifying a specific task, which is complex with natural language
        # For now, we'll return a message asking for clarification
        return {
            "action": "complete",
            "success": False,
            "message": "❌ Please specify which task you'd like to mark as complete by mentioning its title or ID."
        }
    
    elif any(word in command_lower for word in ["delete", "remove"]):
        # This would require identifying a specific task, which is complex with natural language
        # For now, we'll return a message asking for clarification
        return {
            "action": "delete",
            "success": False,
            "message": "❌ Please specify which task you'd like to delete by mentioning its title or ID."
        }
    
    else:
        return {
            "action": "unknown",
            "success": False,
            "message": "❓ I didn't understand that command. You can ask me to add, list, complete, or delete tasks."
        }