from fastapi.testclient import TestClient
from main import app
import uuid

client = TestClient(app)

def test_read_main():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Welcome to the User Generation Service"}

def test_create_user():
    user_data = {
        "name": "Jane Doe",
        "email": "jane.doe@example.com",
        "age": 25,
        "is_active": True
    }
    response = client.post("/users/", json=user_data)
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == user_data["name"]
    assert data["email"] == user_data["email"]
    assert "id" in data
    
    # Verify we can retrieve the user
    user_id = data["id"]
    response = client.get(f"/users/{user_id}")
    assert response.status_code == 200
    assert response.json()["id"] == user_id

def test_read_users():
    response = client.get("/users/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)
