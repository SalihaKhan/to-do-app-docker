from sqlmodel import create_engine
import os
from models import User, Task, Category

# Get database URL from environment variable
# Using Neon PostgreSQL database in production, SQLite for development
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./todo_app.db")

# Create the database engine
# For SQLite, we need to add 'check_same_thread=False' to handle multiple threads
if DATABASE_URL.startswith("sqlite"):
    engine = create_engine(DATABASE_URL, echo=True, connect_args={"check_same_thread": False})
else:
    engine = create_engine(DATABASE_URL, echo=True)

def create_db_and_tables():
    """Create database tables if they don't exist"""
    User.metadata.create_all(engine)
    Task.metadata.create_all(engine)
    Category.metadata.create_all(engine)