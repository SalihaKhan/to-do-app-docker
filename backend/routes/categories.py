from fastapi import APIRouter, HTTPException, status, Depends
from typing import List
from models import Category, CategoryCreate, CategoryRead, CategoryUpdate, User
from auth import get_current_user
from sqlmodel import Session, select, delete
from db import engine
from exceptions import InsufficientPermissionException

router = APIRouter()


@router.get("/categories", response_model=List[CategoryRead])
def read_categories(current_user: User = Depends(get_current_user)):
    """Get all categories for the authenticated user"""
    with Session(engine) as session:
        categories = session.exec(
            select(Category).where(Category.user_id == current_user.id)
        ).all()
        return categories


@router.post("/categories", response_model=CategoryRead, status_code=status.HTTP_201_CREATED)
def create_category(category: CategoryCreate, current_user: User = Depends(get_current_user)):
    """Create a new category for the authenticated user"""
    with Session(engine) as session:
        db_category = Category(
            name=category.name,
            color=category.color,
            user_id=current_user.id
        )
        session.add(db_category)
        session.commit()
        session.refresh(db_category)
        return db_category


@router.get("/categories/{id}", response_model=CategoryRead)
def read_category(id: str, current_user: User = Depends(get_current_user)):
    """Get a specific category by ID"""
    with Session(engine) as session:
        category = session.exec(
            select(Category).where(Category.id == id).where(Category.user_id == current_user.id)
        ).first()
        if not category:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Category not found"
            )
        return category


@router.put("/categories/{id}", response_model=CategoryRead)
def update_category(id: str, category_update: CategoryUpdate, current_user: User = Depends(get_current_user)):
    """Update a specific category by ID"""
    with Session(engine) as session:
        category = session.exec(
            select(Category).where(Category.id == id).where(Category.user_id == current_user.id)
        ).first()
        if not category:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Category not found"
            )

        # Update category fields if provided
        update_data = category_update.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(category, field, value)

        session.add(category)
        session.commit()
        session.refresh(category)
        return category


@router.delete("/categories/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_category(id: str, current_user: User = Depends(get_current_user)):
    """Delete a specific category by ID"""
    with Session(engine) as session:
        category = session.exec(
            select(Category).where(Category.id == id).where(Category.user_id == current_user.id)
        ).first()
        if not category:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Category not found"
            )

        session.delete(category)
        session.commit()
        return