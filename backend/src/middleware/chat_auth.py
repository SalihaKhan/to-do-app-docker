import time
from datetime import datetime
from fastapi import Request, HTTPException, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import jwt, JWTError
from backend.auth import SECRET_KEY, ALGORITHM
from backend.models import User
from sqlmodel import Session, select
from backend.src.config.db_config import get_session
from typing import Optional
import logging


# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

security = HTTPBearer()


async def get_current_user_from_token(token: str) -> Optional[dict]:
    """
    Decode and verify the JWT token to get user information.

    Args:
        token: The JWT token from the Authorization header

    Returns:
        User payload if token is valid, None otherwise
    """
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])

        # Check if token is expired
        exp = payload.get("exp")
        if exp and datetime.utcfromtimestamp(exp) < datetime.utcnow():
            logger.warning("Token expired")
            return None

        user_id: str = payload.get("sub")
        if user_id is None:
            logger.warning("No user ID in token payload")
            return None
        return payload
    except JWTError as e:
        logger.warning(f"JWT decoding error: {str(e)}")
        return None


async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    session: Session = Depends(get_session)
) -> User:
    """
    Get the current user based on the JWT token.

    Args:
        credentials: The HTTP authorization credentials
        session: Database session

    Returns:
        User object if authenticated, raises HTTPException otherwise
    """
    token = credentials.credentials

    user_payload = await get_current_user_from_token(token)
    if user_payload is None:
        raise HTTPException(
            status_code=401,
            detail="Could not validate credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )

    user_id = user_payload.get("sub")
    if user_id is None:
        raise HTTPException(
            status_code=401,
            detail="Could not validate credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # Verify user exists in the database
    statement = select(User).where(User.id == user_id)
    user = session.exec(statement).first()
    if user is None:
        logger.warning(f"User not found in database: {user_id}")
        raise HTTPException(
            status_code=401,
            detail="User not found",
            headers={"WWW-Authenticate": "Bearer"},
        )

    return user


async def chat_auth_middleware(request: Request, call_next):
    """
    Middleware to authenticate chat requests.
    This middleware verifies that the user is authenticated before allowing access to chat endpoints.
    """
    # Skip authentication for certain endpoints (e.g., health checks)
    if request.url.path.endswith("/health") or request.method == "OPTIONS":
        response = await call_next(request)
        return response

    # Rate limiting: Check if the same IP is making too many requests
    # (This is a simplified version - in production, use redis or similar)
    client_ip = request.client.host
    request_time = time.time()

    # For now, just log the request for monitoring
    logger.info(f"Chat request from IP: {client_ip}, Path: {request.url.path}, Method: {request.method}")

    # Check for authorization header
    auth_header = request.headers.get("Authorization")
    if not auth_header or not auth_header.startswith("Bearer "):
        logger.warning(f"Unauthorized request from IP: {client_ip}")
        raise HTTPException(
            status_code=401,
            detail="Authorization header missing or invalid",
            headers={"WWW-Authenticate": "Bearer"},
        )

    token = auth_header[7:]  # Remove "Bearer " prefix

    # Verify the token
    user_payload = await get_current_user_from_token(token)
    if user_payload is None:
        logger.warning(f"Invalid token from IP: {client_ip}")
        raise HTTPException(
            status_code=401,
            detail="Could not validate credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # Add user info to request state for downstream handlers
    request.state.user_id = user_payload.get("sub")
    request.state.user_email = user_payload.get("email")

    # Log successful authentication
    logger.info(f"Successful authentication for user: {request.state.user_id}")

    response = await call_next(request)
    return response


def require_authenticated_user(request: Request) -> str:
    """
    Dependency to require an authenticated user for chat endpoints.

    Args:
        request: The incoming request

    Returns:
        The user ID if authenticated

    Raises:
        HTTPException if not authenticated
    """
    user_id = getattr(request.state, 'user_id', None)
    if not user_id:
        client_ip = request.client.host
        logger.warning(f"Attempt to access protected endpoint without authentication from IP: {client_ip}")
        raise HTTPException(
            status_code=401,
            detail="User not authenticated",
            headers={"WWW-Authenticate": "Bearer"}
        )

    return user_id


def validate_input_sanitize(input_text: str) -> str:
    """
    Sanitize input to prevent injection attacks.

    Args:
        input_text: The input text to sanitize

    Returns:
        Sanitized input text
    """
    if not input_text:
        return input_text

    # Remove potentially dangerous characters/sequences
    sanitized = input_text.replace("<script", "&lt;script").replace("javascript:", "javascript_")

    # Add more sanitization as needed based on your specific requirements
    return sanitized