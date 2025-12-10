from fastapi import APIRouter, HTTPException, Depends, Request
from pydantic import BaseModel
from typing import Optional
import uuid
from datetime import datetime

# Create router
router = APIRouter()

# Pydantic models
class UserRegistration(BaseModel):
    email: str
    password: str
    name: str
    background: Optional[str] = "none"  # software, hardware, hybrid, none

class UserLogin(BaseModel):
    email: str
    password: str

class UserResponse(BaseModel):
    id: str
    email: str
    name: str
    created_at: datetime
    updated_at: datetime
    last_login_at: Optional[datetime]
    is_verified: bool

# Mock user storage (in real app, use database)
mock_users = []

@router.post("/register", response_model=UserResponse)
async def register_user(user_data: UserRegistration):
    """
    Register a new user
    """
    # Check if user already exists
    for user in mock_users:
        if user.email == user_data.email:
            raise HTTPException(status_code=409, detail="User already exists")
    
    # Create new user
    new_user = {
        "id": str(uuid.uuid4()),
        "email": user_data.email,
        "name": user_data.name,
        "background": user_data.background,
        "created_at": datetime.utcnow(),
        "updated_at": datetime.utcnow(),
        "last_login_at": None,
        "is_verified": False
    }
    
    mock_users.append(new_user)
    
    return UserResponse(
        id=new_user["id"],
        email=new_user["email"],
        name=new_user["name"],
        created_at=new_user["created_at"],
        updated_at=new_user["updated_at"],
        last_login_at=new_user["last_login_at"],
        is_verified=new_user["is_verified"]
    )

@router.post("/login")
async def login_user(user_data: UserLogin):
    """
    Login a user
    """
    # Find user
    user = None
    for u in mock_users:
        if u["email"] == user_data.email and u["password"] == user_data.password:
            user = u
            break
    
    if not user:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    
    # Update last login
    user["last_login_at"] = datetime.utcnow()
    user["updated_at"] = datetime.utcnow()
    
    return {
        "token": f"fake-jwt-token-{user['id']}",
        "user": UserResponse(
            id=user["id"],
            email=user["email"],
            name=user["name"],
            created_at=user["created_at"],
            updated_at=user["updated_at"],
            last_login_at=user["last_login_at"],
            is_verified=user["is_verified"]
        )
    }