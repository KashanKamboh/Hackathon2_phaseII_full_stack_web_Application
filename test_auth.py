import requests
import json

# Test the backend authentication endpoints
BASE_URL = "http://localhost:8000"

def test_health():
    """Test if the backend is running"""
    try:
        response = requests.get(f"{BASE_URL}/health")
        print(f"Health check: {response.status_code} - {response.json()}")
        return response.status_code == 200
    except Exception as e:
        print(f"Health check failed: {e}")
        return False

def test_register_user():
    """Test user registration"""
    try:
        user_data = {
            "email": "test@example.com",
            "password": "testpassword123",
            "username": "testuser",
            "full_name": "Test User"
        }

        response = requests.post(f"{BASE_URL}/api/auth/register", json=user_data)
        print(f"Registration: {response.status_code}")
        if response.status_code == 200:
            print(f"Success: {response.json()}")
        else:
            print(f"Error: {response.text}")
        return response.status_code == 200
    except Exception as e:
        print(f"Registration failed: {e}")
        return False

def test_login_user():
    """Test user login"""
    try:
        credentials = {
            "username": "test@example.com",  # Could be email or username
            "password": "testpassword123"
        }

        response = requests.post(f"{BASE_URL}/api/auth/token", json=credentials)
        print(f"Login: {response.status_code}")
        if response.status_code == 200:
            print(f"Success: {response.json()}")
            return response.json()  # Return token data
        else:
            print(f"Error: {response.text}")
            return None
    except Exception as e:
        print(f"Login failed: {e}")
        return None

def test_verify_token(token_data):
    """Test token verification"""
    if not token_data or 'access_token' not in token_data:
        print("No token to verify")
        return False

    try:
        headers = {
            'Authorization': f'Bearer {token_data["access_token"]}'
        }
        response = requests.get(f"{BASE_URL}/api/auth/verify", headers=headers)
        print(f"Token verification: {response.status_code}")
        if response.status_code == 200:
            print(f"Success: {response.json()}")
        else:
            print(f"Error: {response.text}")
        return response.status_code == 200
    except Exception as e:
        print(f"Token verification failed: {e}")
        return False

if __name__ == "__main__":
    print("Testing backend authentication endpoints...")

    if not test_health():
        print("Backend is not running!")
        exit(1)

    print("\n--- Testing Registration ---")
    reg_success = test_register_user()

    print("\n--- Testing Login ---")
    token_data = test_login_user()

    if token_data:
        print("\n--- Testing Token Verification ---")
        test_verify_token(token_data)

    print("\nTests completed.")