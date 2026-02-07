import os
from sqlmodel import create_engine, Session
from dotenv import load_dotenv

load_dotenv()

# Get database URL from environment
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./todo_app.db")

# Create engine with connection pooling settings
engine = create_engine(
    DATABASE_URL,
    # Pool settings for optimal performance
    pool_size=10,
    max_overflow=20,
    pool_pre_ping=True,  # Verify connections before use
    pool_recycle=300,    # Recycle connections after 5 minutes
    echo=False           # Set to True for SQL debug logging
)

def get_session():
    """
    Dependency function to get database session.
    This can be used with FastAPI's dependency injection.
    """
    with Session(engine) as session:
        yield session

def get_db_session():
    """
    Get a database session for direct use.
    """
    return Session(engine)