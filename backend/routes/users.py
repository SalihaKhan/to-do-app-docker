from fastapi import APIRouter, HTTPException, status, Depends
from models import User, UserResponse
from auth import get_current_user
from sqlmodel import Session, select
from db import engine

router = APIRouter()

@router.get("/me", response_model=UserResponse)
def get_current_user_info(current_user: User = Depends(get_current_user)):
    """Get current user info"""
    return UserResponse(
        id=current_user.id,
        email=current_user.email,
        created_at=current_user.created_at,
        updated_at=current_user.updated_at
    )


@router.put("/me", response_model=UserResponse)
def update_current_user_info(user_update: dict, current_user: User = Depends(get_current_user)):
    """Update current user info"""
    with Session(engine) as session:
        db_user = session.exec(select(User).where(User.id == current_user.id)).first()
        
        if not db_user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )
        
        # Update user fields if provided
        for field, value in user_update.items():
            if hasattr(db_user, field) and field in ['email', 'name']:  # Only allow updating specific fields
                setattr(db_user, field, value)
        
        session.add(db_user)
        session.commit()
        session.refresh(db_user)
        
        return UserResponse(
            id=db_user.id,
            email=db_user.email,
            created_at=db_user.created_at,
            updated_at=db_user.updated_at
        )