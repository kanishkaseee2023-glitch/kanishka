from typing import List, Dict, Any
from app.models.quiz import Quiz
from app.services.ai_service import generate_quiz_questions

async def generate_quiz(topic: str, difficulty: str, learning_style: str) -> List[Dict[str, Any]]:
    """Generate a quiz with questions"""
    try:
        questions = await generate_quiz_questions(topic, difficulty, learning_style)
        
        # Format questions for the response
        quiz_questions = []
        for q in questions:
            quiz_questions.append({
                "question": q["question"],
                "options": q["options"],
                "correct_answer": q["correct_answer"],
                "explanation": q.get("explanation", "")
            })
        
        return quiz_questions
    except Exception as e:
        raise Exception(f"Failed to generate quiz: {str(e)}")

def adjust_difficulty(score: float) -> str:
    """Adjust difficulty based on score"""
    if score < 50:
        return "easy"
    elif 50 <= score <= 80:
        return "medium"
    else:
        return "hard"