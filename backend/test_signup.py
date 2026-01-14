#!/usr/bin/env python3
"""Test script to debug the signup endpoint"""

from fastapi.testclient import TestClient
from main import app

def test_register_endpoint():
    client = TestClient(app)
    
    # Test data
    user_data = {
        "email": "test@example.com",
        "password": "TestPass123"
    }
    
    print("Testing signup endpoint...")
    response = client.post("/api/auth/register", json=user_data)
    
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.text}")
    
    if response.status_code != 201:
        print("Error occurred!")
        # Try to get more details if available
        try:
            print(f"Response JSON: {response.json()}")
        except:
            print("Could not parse response as JSON")

if __name__ == "__main__":
    test_register_endpoint()