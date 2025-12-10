from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

# Create router
router = APIRouter()

# Pydantic models
class UserProfileUpdate(BaseModel):
    background: Optional[str] = None  # software, hardware, hybrid, none
    experience_level: Optional[str] = None  # beginner, intermediate, advanced
    preferred_language: Optional[str] = None
    interests: Optional[List[str]] = None

class UserProfileResponse(BaseModel):
    id: int
    user_id: str
    background: str
    experience_level: str
    preferred_language: str
    interests: Optional[str]  # JSON string
    created_at: datetime
    updated_at: datetime

# Mock profile storage (in real app, use database)
mock_profiles = []

@router.get("/", response_model=UserProfileResponse)
async def get_user_profile():
    """
    Get the authenticated user's profile
    """
    # In a real implementation, we would get the user ID from the token
    # For now, returning a mock profile
    if not mock_profiles:
        # Create a default profile if none exists
        profile = {
            "id": 1,
            "user_id": "mock-user-id",
            "background": "none",
            "experience_level": "beginner",
            "preferred_language": "en",
            "interests": '["robotics", "ai"]',
            "created_at": datetime.utcnow(),
            "updated_at": datetime.utcnow()
        }
        mock_profiles.append(profile)
    else:
        profile = mock_profiles[0]
    
    return UserProfileResponse(
        id=profile["id"],
        user_id=profile["user_id"],
        background=profile["background"],
        experience_level=profile["experience_level"],
        preferred_language=profile["preferred_language"],
        interests=profile["interests"],
        created_at=profile["created_at"],
        updated_at=profile["updated_at"]
    )

@router.put("/", response_model=UserProfileResponse)
async def update_user_profile(profile_update: UserProfileUpdate):
    """
    Update the authenticated user's profile
    """
    # In a real implementation, we would get the user ID from the token
    # For now, updating the mock profile
    if not mock_profiles:
        # Create a default profile if none exists
        profile = {
            "id": 1,
            "user_id": "mock-user-id",
            "background": profile_update.background or "none",
            "experience_level": profile_update.experience_level or "beginner",
            "preferred_language": profile_update.preferred_language or "en",
            "interests": str(profile_update.interests) if profile_update.interests else '[]',
            "created_at": datetime.utcnow(),
            "updated_at": datetime.utcnow()
        }
        mock_profiles.append(profile)
    else:
        profile = mock_profiles[0]
        if profile_update.background is not None:
            profile["background"] = profile_update.background
        if profile_update.experience_level is not None:
            profile["experience_level"] = profile_update.experience_level
        if profile_update.preferred_language is not None:
            profile["preferred_language"] = profile_update.preferred_language
        if profile_update.interests is not None:
            profile["interests"] = str(profile_update.interests)
        profile["updated_at"] = datetime.utcnow()
    
    return UserProfileResponse(
        id=profile["id"],
        user_id=profile["user_id"],
        background=profile["background"],
        experience_level=profile["experience_level"],
        preferred_language=profile["preferred_language"],
        interests=profile["interests"],
        created_at=profile["created_at"],
        updated_at=profile["updated_at"]
    )