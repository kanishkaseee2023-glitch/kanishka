from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List
from app.models.user import User
from app.services.user_service import create_user, get_user_by_username, update_user

router = APIRouter()

class UserCreate(BaseModel):
    username: str
    email: str
    learning_style: str  # visual, auditory, kinesthetic
    skill_level: str  # beginner, intermediate, advanced
    weak_topics: List[str] = []

class UserProfile(BaseModel):
    id: str
    username: str
    email: str
    learning_style: str
    skill_level: str
    weak_topics: List[str]

@router.post("/", response_model=UserProfile)
async def create_user_endpoint(user: UserCreate):
    """Create a new user"""
    existing_user = await get_user_by_username(user.username)
    if existing_user:
        raise HTTPException(status_code=400, detail="Username already exists")
    
    user_id = await create_user(user.dict())
    created_user = await get_user_by_username(user.username)
    return UserProfile(**created_user.dict())

@router.get("/{username}", response_model=UserProfile)
async def get_user_profile(username: str):
    """Get user profile by username"""
    user = await get_user_by_username(username)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return UserProfile(**user.dict())

@router.put("/{username}", response_model=UserProfile)
async def update_user_profile(username: str, user_update: UserCreate):
    """Update user profile"""
    updated_user = await update_user(username, user_update.dict())
    if not updated_user:
        raise HTTPException(status_code=404, detail="User not found")
    return UserProfile(**updated_user.dict())