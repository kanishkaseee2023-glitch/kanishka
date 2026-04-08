from pydantic import BaseModel, Field
from bson import ObjectId
from typing import List, Optional

class User(BaseModel):
    id: Optional[str] = Field(default_factory=lambda: str(ObjectId()), alias="_id")
    username: str
    email: str
    learning_style: str  # e.g., 'visual', 'auditory', 'kinesthetic'
    skill_level: str  # e.g., 'beginner', 'intermediate', 'advanced'
    weak_topics: List[str] = []  # List of topics the user struggles with

    class Config:
        allow_population_by_field_name = True
        arbitrary_types_allowed = True