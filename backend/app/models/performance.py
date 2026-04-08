from pydantic import BaseModel
from bson import ObjectId
from typing import Optional

class Performance(BaseModel):
    id: Optional[str] = None
    user_id: str
    score: float
    time_taken: float
    attempts: int

    class Config:
        orm_mode = True
        arbitrary_types_allowed = True

    def __init__(self, **data):
        super().__init__(**data)
        if 'id' in data:
            self.id = str(data['id'])  # Convert ObjectId to string for easier handling
        else:
            self.id = None