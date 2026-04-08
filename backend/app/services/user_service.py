from bson import ObjectId
from app.database.client import get_user_collection
from app.models.user import User

async def create_user(user_data: dict):
    """Create a new user"""
    user_collection = get_user_collection()
    user = User(**user_data)
    result = await user_collection.insert_one(user.dict(by_alias=True))
    return str(result.inserted_id)

async def get_user(user_id: str):
    """Get user by ID"""
    user_collection = get_user_collection()
    user = await user_collection.find_one({"_id": ObjectId(user_id)})
    if not user:
        return None
    user["id"] = str(user["_id"])
    return User(**user)

async def get_user_by_username(username: str):
    """Get user by username"""
    user_collection = get_user_collection()
    user = await user_collection.find_one({"username": username})
    if not user:
        return None
    user["id"] = str(user["_id"])
    return User(**user)

async def update_user(username: str, update_data: dict):
    """Update user profile"""
    user_collection = get_user_collection()
    result = await user_collection.update_one(
        {"username": username}, 
        {"$set": update_data}
    )
    if result.modified_count == 0:
        return None
    return await get_user_by_username(username)

async def get_user_learning_style(user_id: str):
    """Get user's learning style"""
    user = await get_user(user_id)
    return user.learning_style if user else None

async def get_user_weak_topics(user_id: str):
    """Get user's weak topics"""
    user = await get_user(user_id)
    return user.weak_topics if user else []