from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List
from app.models.performance import Performance
from app.database.client import get_performance_collection
from app.services.quiz_service import adjust_difficulty
from bson import ObjectId

router = APIRouter()

class PerformanceData(BaseModel):
    user_id: str
    score: float
    time_taken: float
    attempts: int

class PerformanceResponse(BaseModel):
    id: str
    user_id: str
    score: float
    time_taken: float
    attempts: int
    next_difficulty: str

@router.post("/", response_model=PerformanceResponse)
async def create_performance(performance_data: PerformanceData):
    """Save performance data and suggest next difficulty"""
    performance_collection = get_performance_collection()
    
    performance = Performance(**performance_data.dict())
    performance_dict = performance.dict()
    performance_dict["_id"] = ObjectId()
    
    result = await performance_collection.insert_one(performance_dict)
    if not result.inserted_id:
        raise HTTPException(status_code=400, detail="Performance data could not be saved")
    
    next_difficulty = adjust_difficulty(performance_data.score)
    
    return PerformanceResponse(
        id=str(result.inserted_id),
        user_id=performance_data.user_id,
        score=performance_data.score,
        time_taken=performance_data.time_taken,
        attempts=performance_data.attempts,
        next_difficulty=next_difficulty
    )

@router.get("/{user_id}", response_model=List[PerformanceResponse])
async def get_performance(user_id: str):
    """Get performance history for a user"""
    performance_collection = get_performance_collection()
    
    cursor = performance_collection.find({"user_id": user_id})
    performances = []
    
    async for doc in cursor:
        next_difficulty = adjust_difficulty(doc["score"])
        performances.append(PerformanceResponse(
            id=str(doc["_id"]),
            user_id=doc["user_id"],
            score=doc["score"],
            time_taken=doc["time_taken"],
            attempts=doc["attempts"],
            next_difficulty=next_difficulty
        ))
    
    if not performances:
        raise HTTPException(status_code=404, detail="No performance data found for this user")
    
    return performances