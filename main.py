from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Optional, List
import uuid

app = FastAPI()

# User Model
class UserBase(BaseModel):
    name: str = Field(..., example="John Doe")
    email: str = Field(..., example="john.doe@example.com")
    age: Optional[int] = Field(None, example=30)
    is_active: bool = Field(True, example=True)

class UserCreate(UserBase):
    pass

class User(UserBase):
    id: str

# In-memory storage for simplicity
users_db: List[User] = []

@app.post("/users/", response_model=User, status_code=201)
async def create_user(user: UserCreate):
    new_user = User(id=str(uuid.uuid4()), **user.model_dump())
    users_db.append(new_user)
    return new_user

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)

@app.get("/users/", response_model=List[User])
async def read_users():
    return users_db

@app.get("/users/{user_id}", response_model=User)
async def read_user(user_id: str):
    for user in users_db:
        if user.id == user_id:
            return user
    raise HTTPException(status_code=404, detail="User not found")

@app.get("/")
async def root():
    return {"message": "Welcome to the User Generation Service"}
