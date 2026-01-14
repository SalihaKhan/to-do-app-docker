from fastapi import APIRouter, HTTPException, status, Depends
from datetime import datetime, timedelta
from models import User, UserCreate, UserLogin, Token, UserResponse
from auth import authenticate_user, create_access_token, get_password_hash, get_current_user
from sqlmodel import Session, select
from db import engine
from typing import Optional
from exceptions import UserAlreadyExistsException, InvalidCredentialsException, InvalidPasswordException

router = APIRouter()

@router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def register(user: UserCreate):
    """Register a new user"""
    with Session(engine) as session:
        # Check if user already exists
        existing_user = session.exec(select(User).where(User.email == user.email)).first()
        if existing_user:
            raise UserAlreadyExistsException(user.email)

        # Validate password complexity
        password = user.password
        if len(password) < 8:
            raise InvalidPasswordException("Password must be at least 8 characters")

        # Check for at least one uppercase, one lowercase, and one number
        has_upper = any(c.isupper() for c in password)
        has_lower = any(c.islower() for c in password)
        has_digit = any(c.isdigit() for c in password)

        if not (has_upper and has_lower and has_digit):
            raise InvalidPasswordException("Password must contain at least one uppercase letter, one lowercase letter, and one number")

        # Hash the password
        hashed_password = get_password_hash(password)

        # Create new user
        db_user = User(email=user.email, password=hashed_password)
        session.add(db_user)
        session.commit()
        session.refresh(db_user)

        return UserResponse(
            id=db_user.id,
            email=db_user.email,
            created_at=db_user.created_at,
            updated_at=db_user.updated_at
        )


@router.post("/login", response_model=Token)
def login(user_credentials: UserLogin):
    """Login an existing user"""
    user = authenticate_user(user_credentials.email, user_credentials.password)
    if not user:
        raise InvalidCredentialsException()

    # Create access token
    access_token_expires = timedelta(days=7)  # Token expires in 7 days
    access_token = create_access_token(
        data={"sub": user.id}, expires_delta=access_token_expires
    )

    return Token(
        access_token=access_token,
        token_type="bearer",
        expires_at=datetime.utcnow() + access_token_expires
    )


@router.post("/logout")
def logout():
    """Logout the current user (client-side token removal is sufficient)"""
    # In a stateless JWT system, the server doesn't store tokens
    # So logout is handled on the client side by removing the token
    return {"message": "Logged out successfully"}


@router.get("/profile", response_model=UserResponse)
def get_profile(current_user: User = Depends(get_current_user)):
    """Get the current user's profile information"""
    return UserResponse(
        id=current_user.id,
        email=current_user.email,
        created_at=current_user.created_at,
        updated_at=current_user.updated_at
    )


@router.post("/refresh", response_model=Token)
def refresh_token(current_user: User = Depends(get_current_user)):
    """Refresh the JWT token"""
    # Create a new access token with extended expiration
    access_token_expires = timedelta(days=7)  # Token expires in 7 days
    access_token = create_access_token(
        data={"sub": current_user.id}, expires_delta=access_token_expires
    )

    return Token(
        access_token=access_token,
        token_type="bearer",
        expires_at=datetime.utcnow() + access_token_expires
    )