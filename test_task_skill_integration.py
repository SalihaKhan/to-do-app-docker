"""
Test script to verify the task management skill integration with MCP tools.
"""
import requests
import json
from datetime import datetime, timedelta
from jose import jwt
import os

# Configuration
BASE_URL = "http://localhost:8000"
API_PREFIX = "/api/v1"

# Secret key for JWT encoding/decoding (should match backend)
SECRET_KEY = os.getenv("BETTER_AUTH_SECRET", os.getenv("SECRET_KEY", "your-secret-key-change-in-production"))
ALGORITHM = "HS256"

def create_test_token(user_id: str = "test_user_123"):
    """Create a test JWT token for testing purposes."""
    # In a real scenario, we would use an actual user from the database
    # For testing, we'll create a mock token
    payload = {
        "sub": user_id,
        "exp": datetime.utcnow() + timedelta(hours=1),
        "type": "access"
    }
    token = jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)
    return token

def test_task_management_skill():
    """Test the task management skill functionality."""
    print("Testing task management skill integration...")
    
    # Create a test token
    test_token = create_test_token()
    
    # Test 1: Add a task using natural language
    print("\n1. Testing task creation with natural language...")
    try:
        response = requests.post(
            f"{BASE_URL}{API_PREFIX}/task-command",
            headers={
                "Authorization": f"Bearer {test_token}",
                "Content-Type": "application/json"
            },
            json={"command": "Add a task to buy groceries"}
        )
        if response.status_code == 200:
            result = response.json()
            print(f"[SUCCESS] Task creation successful: {result.get('message', 'No message')}")
        else:
            print(f"[ERROR] Task creation failed with status {response.status_code}: {response.text}")
    except Exception as e:
        print(f"[ERROR] Task creation error: {e}")

    # Test 2: List tasks
    print("\n2. Testing task listing...")
    try:
        response = requests.get(
            f"{BASE_URL}{API_PREFIX}/todos",
            headers={
                "Authorization": f"Bearer {test_token}",
                "Content-Type": "application/json"
            }
        )
        if response.status_code == 200:
            tasks = response.json()
            print(f"[SUCCESS] Task listing successful: Found {len(tasks)} tasks")
        else:
            print(f"[ERROR] Task listing failed with status {response.status_code}: {response.text}")
    except Exception as e:
        print(f"[ERROR] Task listing error: {e}")

    # Test 3: Test MCP endpoint (if available)
    print("\n3. Testing MCP adapter...")
    try:
        response = requests.post(
            f"{BASE_URL}{API_PREFIX}/mcp/execute-task-skill",
            headers={"Content-Type": "application/json"},
            json={
                "command": "Add a task to call mom",
                "user_token": test_token
            }
        )
        if response.status_code == 200:
            result = response.json()
            print(f"[SUCCESS] MCP adapter successful: {result.get('message', 'No message')}")
        else:
            print(f"[ERROR] MCP adapter failed with status {response.status_code}: {response.text}")
    except Exception as e:
        print(f"[ERROR] MCP adapter error: {e}")

    # Test 4: Get tool definition
    print("\n4. Testing tool definition retrieval...")
    try:
        response = requests.get(
            f"{BASE_URL}{API_PREFIX}/mcp/tool-definition"
        )
        if response.status_code == 200:
            result = response.json()
            print(f"[SUCCESS] Tool definition retrieved: {result.get('name', 'Unknown')}")
        else:
            print(f"[ERROR] Tool definition retrieval failed with status {response.status_code}: {response.text}")
    except Exception as e:
        print(f"[ERROR] Tool definition retrieval error: {e}")

    print("\nTask management skill integration tests completed.")


if __name__ == "__main__":
    test_task_management_skill()