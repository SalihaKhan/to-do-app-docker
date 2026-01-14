from fastapi import APIRouter, HTTPException, status, Depends
from typing import List
from models import Task, TaskCreate, TaskRead, TaskUpdate, TaskPatch, User
from auth import get_current_user
from sqlmodel import Session, select, delete
from db import engine
from exceptions import TaskNotFoundException, InsufficientPermissionException

router = APIRouter()

@router.get("/tasks/{user_id}", response_model=List[TaskRead])
def read_tasks(user_id: str, current_user: User = Depends(get_current_user)):
    """Get all tasks for the authenticated user"""
    # Verify that the user_id in the URL matches the authenticated user
    if current_user.id != user_id:
        raise InsufficientPermissionException()

    with Session(engine) as session:
        tasks = session.exec(
            select(Task).where(Task.user_id == current_user.id)
        ).all()
        return tasks


@router.post("/tasks/{user_id}", response_model=TaskRead, status_code=status.HTTP_201_CREATED)
def create_task(user_id: str, task: TaskCreate, current_user: User = Depends(get_current_user)):
    """Create a new task for the authenticated user"""
    # Verify that the user_id in the URL matches the authenticated user
    if current_user.id != user_id:
        raise InsufficientPermissionException()

    with Session(engine) as session:
        db_task = Task(
            title=task.title,
            description=task.description,
            status=task.status,
            user_id=current_user.id
        )
        session.add(db_task)
        session.commit()
        session.refresh(db_task)
        return db_task


@router.get("/tasks/{user_id}/{task_id}", response_model=TaskRead)
def read_task(user_id: str, task_id: str, current_user: User = Depends(get_current_user)):
    """Get a specific task by ID"""
    # Verify that the user_id in the URL matches the authenticated user
    if current_user.id != user_id:
        raise InsufficientPermissionException()

    with Session(engine) as session:
        task = session.exec(
            select(Task).where(Task.id == task_id).where(Task.user_id == current_user.id)
        ).first()
        if not task:
            raise TaskNotFoundException()
        return task


@router.put("/tasks/{user_id}/{task_id}", response_model=TaskRead)
def update_task(user_id: str, task_id: str, task_update: TaskUpdate, current_user: User = Depends(get_current_user)):
    """Update a specific task by ID"""
    # Verify that the user_id in the URL matches the authenticated user
    if current_user.id != user_id:
        raise InsufficientPermissionException()

    with Session(engine) as session:
        task = session.exec(
            select(Task).where(Task.id == task_id).where(Task.user_id == current_user.id)
        ).first()
        if not task:
            raise TaskNotFoundException()

        # Update task fields if provided
        update_data = task_update.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(task, field, value)

        session.add(task)
        session.commit()
        session.refresh(task)
        return task


@router.delete("/tasks/{user_id}/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(user_id: str, task_id: str, current_user: User = Depends(get_current_user)):
    """Delete a specific task by ID"""
    # Verify that the user_id in the URL matches the authenticated user
    if current_user.id != user_id:
        raise InsufficientPermissionException()

    with Session(engine) as session:
        task = session.exec(
            select(Task).where(Task.id == task_id).where(Task.user_id == current_user.id)
        ).first()
        if not task:
            raise TaskNotFoundException()

        session.delete(task)
        session.commit()
        return


@router.patch("/tasks/{user_id}/{task_id}/complete", response_model=TaskRead)
def toggle_task_completion(user_id: str, task_id: str, task_patch: TaskPatch, current_user: User = Depends(get_current_user)):
    """Toggle the completion status of a task"""
    # Verify that the user_id in the URL matches the authenticated user
    if current_user.id != user_id:
        raise InsufficientPermissionException()

    with Session(engine) as session:
        task = session.exec(
            select(Task).where(Task.id == task_id).where(Task.user_id == current_user.id)
        ).first()
        if not task:
            raise TaskNotFoundException()

        # Update the status based on the completed flag
        if task_patch.completed is not None:
            if task_patch.completed:
                task.status = "completed"
            else:
                task.status = "pending"

        session.add(task)
        session.commit()
        session.refresh(task)
        return task