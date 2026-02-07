from fastapi import APIRouter, HTTPException, status, Depends
from typing import List
from models import Task, TaskCreate, TaskRead, TaskUpdate, TaskPatch, User
from auth import get_current_user
from sqlmodel import Session, select, delete
from db import engine
from exceptions import TaskNotFoundException, InsufficientPermissionException

router = APIRouter()

@router.get("/todos", response_model=List[TaskRead])
def read_todos(current_user: User = Depends(get_current_user)):
    """Get all todos for the authenticated user"""
    with Session(engine) as session:
        todos = session.exec(
            select(Task).where(Task.user_id == current_user.id)
        ).all()
        return todos


@router.post("/todos", response_model=TaskRead, status_code=status.HTTP_201_CREATED)
def create_todo(todo: TaskCreate, current_user: User = Depends(get_current_user)):
    """Create a new todo for the authenticated user"""
    with Session(engine) as session:
        db_todo = Task(
            title=todo.title,
            description=todo.description,
            status=todo.status,
            priority=getattr(todo, 'priority', 'medium'),  # Use getattr to handle missing priority field
            due_date=getattr(todo, 'due_date', None),      # Use getattr to handle missing due_date field
            user_id=current_user.id
        )
        session.add(db_todo)
        session.commit()
        session.refresh(db_todo)
        return db_todo


@router.get("/todos/{id}", response_model=TaskRead)
def read_todo(id: str, current_user: User = Depends(get_current_user)):
    """Get a specific todo by ID"""
    with Session(engine) as session:
        todo = session.exec(
            select(Task).where(Task.id == id).where(Task.user_id == current_user.id)
        ).first()
        if not todo:
            raise TaskNotFoundException()
        return todo


@router.put("/todos/{id}", response_model=TaskRead)
def update_todo(id: str, todo_update: TaskUpdate, current_user: User = Depends(get_current_user)):
    """Update a specific todo by ID"""
    with Session(engine) as session:
        todo = session.exec(
            select(Task).where(Task.id == id).where(Task.user_id == current_user.id)
        ).first()
        if not todo:
            raise TaskNotFoundException()

        # Update todo fields if provided
        update_data = todo_update.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(todo, field, value)

        session.add(todo)
        session.commit()
        session.refresh(todo)
        return todo


@router.delete("/todos/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_todo(id: str, current_user: User = Depends(get_current_user)):
    """Delete a specific todo by ID"""
    with Session(engine) as session:
        todo = session.exec(
            select(Task).where(Task.id == id).where(Task.user_id == current_user.id)
        ).first()
        if not todo:
            raise TaskNotFoundException()

        session.delete(todo)
        session.commit()
        return


@router.patch("/todos/{id}/complete", response_model=TaskRead)
def toggle_todo_completion(id: str, task_patch: TaskPatch, current_user: User = Depends(get_current_user)):
    """Toggle the completion status of a todo"""
    with Session(engine) as session:
        todo = session.exec(
            select(Task).where(Task.id == id).where(Task.user_id == current_user.id)
        ).first()
        if not todo:
            raise TaskNotFoundException()

        # Update the status based on the completed flag or status field
        if task_patch.completed is not None:
            if task_patch.completed:
                todo.status = "completed"
            else:
                todo.status = "pending"
        elif task_patch.status is not None:
            todo.status = task_patch.status

        session.add(todo)
        session.commit()
        session.refresh(todo)
        return todo