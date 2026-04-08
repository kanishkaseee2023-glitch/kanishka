from pydantic import BaseModel
from bson import ObjectId
from typing import List, Optional

class User(BaseModel):
    id: str
    username: str
    learning_style: str  # visual, auditory, kinesthetic
    skill_level: str
    weak_topics: List[str]

class Quiz(BaseModel):
    id: str
    topic: str
    difficulty: str
    questions: List[dict]  # Each question can be a dict with question text, options, and answer

class Performance(BaseModel):
    id: str
    user_id: str
    score: float
    time_taken: float
    attempts: int

# MongoDB ObjectId handling
class PyObjectId(ObjectId):
    @classmethod
    def __get_validators__(cls):
        yield cls.validate

    @classmethod
    def validate(cls, v):
        if not ObjectId.is_valid(v):
            raise ValueError('Invalid ObjectId')
        return ObjectId(v)