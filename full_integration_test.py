"""
Test script to verify the task management skill integration with MCP tools.
"""
import requests
import json
from datetime import datetime, timedelta
import os

# Configuration
BASE_URL = "http://localhost:8000"
API_PREFIX = "/api/v1"

def test_full_integration():
    """Test the full integration including user registration and authentication."""
    print("Testing full task management skill integration...")
    
    # Step 1: Login or register a test user
    print("\n1. Logging in or registering a test user...")
    try:
        # Try to register a new user with unique email
        user_data_reg = {
            "email": f"testuser_{datetime.now().strftime('%Y%m%d_%H%M%S')}@example.com",
            "password": "SecurePassword123",
            "name": "Test User"
        }
        response = requests.post(
            f"{BASE_URL}{API_PREFIX}/auth/register",
            headers={"Content-Type": "application/json"},
            json=user_data_reg
        )
        if response.status_code in [200, 201]:
            auth_result = response.json()
            token = auth_result.get("access_token")
            print(f"[SUCCESS] User registered, got token: {token[:10]}...")
        else:
            print(f"[ERROR] User registration failed with status {response.status_code}: {response.text}")
            return
    except Exception as e:
        print(f"[ERROR] User authentication error: {e}")
        return
    
    # Step 2: Add a task using natural language
    print("\n2. Testing task creation with natural language...")
    try:
        response = requests.post(
            f"{BASE_URL}{API_PREFIX}/skill/task-command",
            headers={
                "Authorization": f"Bearer {token}",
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
    
    # Step 3: List tasks
    print("\n3. Testing task listing...")
    try:
        response = requests.get(
            f"{BASE_URL}{API_PREFIX}/todos",
            headers={
                "Authorization": f"Bearer {token}",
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
    
    # Step 4: Test MCP endpoint with the valid token
    print("\n4. Testing MCP adapter...")
    try:
        response = requests.post(
            f"{BASE_URL}{API_PREFIX}/mcp/execute-task-skill",
            headers={"Content-Type": "application/json"},
            json={
                "command": "Add a task to call mom",
                "user_token": token
            }
        )
        if response.status_code == 200:
            result = response.json()
            print(f"[SUCCESS] MCP adapter successful: {result.get('message', 'No message')}")
        else:
            print(f"[ERROR] MCP adapter failed with status {response.status_code}: {response.text}")
    except Exception as e:
        print(f"[ERROR] MCP adapter error: {e}")
    
    # Step 5: Get tool definition
    print("\n5. Testing tool definition retrieval...")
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

    print("\nFull integration tests completed.")

if __name__ == "__main__":
    test_full_integration()