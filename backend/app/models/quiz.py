from pydantic import BaseModel
from typing import List, Optional

class QuizOption(BaseModel):
    option: str
    is_correct: bool

class Quiz(BaseModel):
    topic: str
    difficulty: str
    questions: List[str]
    options: List[List[QuizOption]]
    answers: List[str]
    learning_style: Optional[str] = None

    class Config:
        orm_mode = True