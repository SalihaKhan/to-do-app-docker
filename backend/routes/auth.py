from fastapi import APIRouter, HTTPException, status, Depends
from datetime import datetime, timedelta
from models import User, UserCreate, UserLogin, Token, UserResponse
from auth import authenticate_user, create_access_token, create_refresh_token, get_password_hash, get_current_user
from sqlmodel import Session, select
from db import engine
from typing import Optional
from exceptions import UserAlreadyExistsException, InvalidCredentialsException, InvalidPasswordException

router = APIRouter()

@router.post("/register", response_model=Token)  # Changed response model to match spec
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
        db_user = User(email=user.email, password=hashed_password, name=user.name)  # Added name field
        session.add(db_user)
        session.commit()
        session.refresh(db_user)

        # Create access and refresh tokens
        access_token_expires = timedelta(minutes=30)  # Short-lived access token per spec
        refresh_token_expires = timedelta(days=7)  # Longer-lived refresh token

        access_token = create_access_token(
            data={"sub": db_user.id}, expires_delta=access_token_expires
        )
        refresh_token_value = create_refresh_token(
            data={"sub": db_user.id}, expires_delta=refresh_token_expires
        )

        return Token(
            access_token=access_token,
            token_type="bearer",
            expires_at=datetime.utcnow() + access_token_expires,
            refresh_token=refresh_token_value
        )


@router.post("/login", response_model=Token)  # Changed response model to match spec
def login(user_credentials: UserLogin):
    """Login an existing user"""
    user = authenticate_user(user_credentials.email, user_credentials.password)
    if not user:
        raise InvalidCredentialsException()

    # Create access and refresh tokens
    access_token_expires = timedelta(minutes=30)  # Short-lived access token per spec
    refresh_token_expires = timedelta(days=7)  # Longer-lived refresh token

    access_token = create_access_token(
        data={"sub": user.id}, expires_delta=access_token_expires
    )
    refresh_token_value = create_refresh_token(
        data={"sub": user.id}, expires_delta=refresh_token_expires
    )

    return Token(
        access_token=access_token,
        token_type="bearer",
        expires_at=datetime.utcnow() + access_token_expires,
        refresh_token=refresh_token_value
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
        name=current_user.name,  # Added name field
        created_at=current_user.created_at,
        updated_at=current_user.updated_at
    )


@router.post("/refresh", response_model=Token)  # Updated to match spec
def refresh_token(refresh_token_data: dict):
    """Refresh the JWT token"""
    # Extract refresh token from request body
    refresh_token_str = refresh_token_data.get("refresh_token")

    if not refresh_token_str:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Refresh token is required"
        )

    from auth import SECRET_KEY, ALGORITHM
    from jose import jwt
    from jose.exceptions import JWTError

    try:
        # Decode the refresh token
        payload = jwt.decode(refresh_token_str, SECRET_KEY, algorithms=[ALGORITHM])
        token_type = payload.get("type")

        # Verify this is indeed a refresh token
        if token_type != "refresh":
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Invalid token type"
            )

        user_id: str = payload.get("sub")
        if user_id is None:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Could not validate credentials"
            )
    except JWTError:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Could not validate credentials"
        )

    # Create new access token
    access_token_expires = timedelta(minutes=30)  # Short-lived access token per spec
    access_token = create_access_token(
        data={"sub": user_id}, expires_delta=access_token_expires
    )

    # Create new refresh token to replace the old one
    refresh_token_expires = timedelta(days=7)  # Longer-lived refresh token
    new_refresh_token = create_refresh_token(
        data={"sub": user_id}, expires_delta=refresh_token_expires
    )

    return Token(
        access_token=access_token,
        token_type="bearer",
        expires_at=datetime.utcnow() + access_token_expires,
        refresh_token=new_refresh_token
    )