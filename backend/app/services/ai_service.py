import openai
from app.core.config import settings

client = openai.OpenAI(api_key=settings.openai_api_key)

async def generate_quiz_questions(topic: str, difficulty: str, learning_style: str, num_questions: int = 5):
    """Generate quiz questions using OpenAI API"""
    prompt = f"""
    Generate {num_questions} multiple-choice questions on the topic "{topic}" at {difficulty} difficulty level.
    The questions should be suitable for a {learning_style} learner.
    
    Each question should have:
    - A clear question
    - 4 options (A, B, C, D)
    - The correct answer
    - A brief explanation
    
    Format the response as a JSON array of objects with keys: question, options (array), correct_answer, explanation
    """
    
    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a helpful educational assistant that creates high-quality quiz questions."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=2000
        )
        
        content = response.choices[0].message.content
        # Parse the JSON response
        import json
        questions = json.loads(content)
        return questions
        
    except Exception as e:
        # Fallback to simple questions if AI fails
        return [
            {
                "question": f"What is a basic concept in {topic}?",
                "options": ["Option A", "Option B", "Option C", "Option D"],
                "correct_answer": "A",
                "explanation": "This is a sample question."
            }
        ]

async def generate_explanation(question: str):
    """Generate explanation for a question"""
    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "user", "content": f"Provide a detailed explanation for this question: {question}"}
            ],
            temperature=0.3,
            max_tokens=500
        )
        return response.choices[0].message.content
    except Exception as e:
        return "Explanation not available at the moment."

async def generate_hint(question: str):
    """Generate a hint for a question"""
    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "user", "content": f"Give a helpful hint for this question without giving away the answer: {question}"}
            ],
            temperature=0.3,
            max_tokens=200
        )
        return response.choices[0].message.content
    except Exception as e:
        return "Think carefully about the concepts involved."