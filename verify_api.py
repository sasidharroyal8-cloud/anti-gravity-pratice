import requests
import sys

def verify():
    try:
        # Create User
        response = requests.post("http://127.0.0.1:8000/users/", json={
            "name": "Verification User",
            "email": "verify@example.com",
            "age": 40,
            "is_active": True
        })
        if response.status_code == 201:
            print("Create User: SUCCESS")
            user = response.json()
            print(f"Created user: {user}")
            
            # Get User
            user_id = user["id"]
            response = requests.get(f"http://127.0.0.1:8000/users/{user_id}")
            if response.status_code == 200:
                print("Get User: SUCCESS")
            else:
                print(f"Get User: FAILED {response.status_code} {response.text}")
        else:
            print(f"Create User: FAILED {response.status_code} {response.text}")
            
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    verify()
