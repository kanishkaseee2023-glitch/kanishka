# Adaptive Learning Platform - Backend

## Overview
This backend is built using FastAPI and serves as the core of the Adaptive Learning Platform. It provides APIs for user management, quiz generation, performance tracking, and integrates with the OpenAI API for enhanced learning experiences.

## Project Structure
```
backend/
├── app/
│   ├── main.py                # Entry point of the FastAPI application
│   ├── api/
│   │   ├── routes/
│   │   │   ├── users.py       # User-related API endpoints
│   │   │   ├── quiz.py        # Quiz generation API endpoints
│   │   │   └── performance.py  # Performance tracking endpoints
│   ├── models/
│   │   ├── user.py            # User model for MongoDB
│   │   ├── quiz.py            # Quiz model for MongoDB
│   │   └── performance.py      # Performance model for MongoDB
│   ├── services/
│   │   ├── ai_service.py      # Functions to interact with OpenAI API
│   │   ├── quiz_service.py     # Quiz-related logic
│   │   └── user_service.py     # User-related logic
│   ├── database/
│   │   ├── client.py          # MongoDB client connection
│   │   └── schemas.py         # Database schemas for models
│   └── core/
│       └── config.py          # Configuration settings
├── requirements.txt            # Dependencies for the backend application
└── README.md                   # Documentation for backend setup and usage
```

## Setup Instructions

1. **Clone the Repository**
   ```
   git clone <repository-url>
   cd adaptive-learning-platform/backend
   ```

2. **Install Dependencies**
   Ensure you have Python 3.7+ and pip installed. Then run:
   ```
   pip install -r requirements.txt
   ```

3. **Run the Application**
   Start the FastAPI application using:
   ```
   uvicorn app.main:app --reload
   ```
   The application will be available at `http://127.0.0.1:8000`.

4. **API Documentation**
   Access the automatically generated API documentation at `http://127.0.0.1:8000/docs`.

## Features

- **User Profile Management**: Create and manage user profiles, including learning styles and weak topics.
- **Quiz Generation**: Dynamically generate quizzes based on user preferences and performance.
- **Performance Tracking**: Store and analyze user performance data to adapt learning paths.
- **AI Integration**: Utilize OpenAI API for generating questions, explanations, and hints.

## Contributing
Contributions are welcome! Please submit a pull request or open an issue for any enhancements or bug fixes.

## License
This project is licensed under the MIT License. See the LICENSE file for more details.