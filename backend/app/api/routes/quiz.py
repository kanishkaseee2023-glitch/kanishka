from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List
from app.services.quiz_service import generate_quiz

router = APIRouter()

class QuizRequest(BaseModel):
    topic: str
    difficulty: str
    learning_style: str

class QuizOption(BaseModel):
    option: str

class QuizQuestion(BaseModel):
    question: str
    options: List[str]
    correct_answer: str
    explanation: str = ""

class QuizResponse(BaseModel):
    questions: List[QuizQuestion]

@router.post("/generate-quiz", response_model=QuizResponse)
async def create_quiz(quiz_request: QuizRequest):
    """Generate a quiz based on topic, difficulty, and learning style"""
    try:
        questions = await generate_quiz(
            quiz_request.topic, 
            quiz_request.difficulty, 
            quiz_request.learning_style
        )
        
        quiz_questions = [
            QuizQuestion(
                question=q["question"],
                options=q["options"],
                correct_answer=q["correct_answer"],
                explanation=q.get("explanation", "")
            ) for q in questions
        ]
        
        return QuizResponse(questions=quiz_questions)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to generate quiz: {str(e)}")