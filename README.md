# Adaptive Learning Platform

## Overview
The Adaptive Learning Platform is designed to provide personalized learning experiences through adaptive quizzes and performance tracking. It utilizes AI to generate questions and explanations, catering to different learning styles and skill levels.

## Tech Stack
- **Backend**: Python (FastAPI)
- **Frontend**: React.js with Tailwind CSS
- **Database**: MongoDB
- **AI Integration**: OpenAI API

## Features
1. **User Profile Management**: Create and manage user profiles, including learning styles and weak topics.
2. **Dynamic Quiz Generation**: Generate quizzes based on topics, difficulty levels, and learning styles.
3. **Performance Tracking**: Track user performance, including scores, time taken, and attempts.
4. **Adaptive Learning Engine**: Adjust quiz difficulty based on user performance.
5. **AI Integration**: Utilize OpenAI API for generating questions, explanations, and hints.

## Project Structure
```
adaptive-learning-platform
├── backend
│   ├── app
│   │   ├── main.py
│   │   ├── api
│   │   │   └── routes
│   │   │       ├── users.py
│   │   │       ├── quiz.py
│   │   │       └── performance.py
│   │   ├── models
│   │   │   ├── user.py
│   │   │   ├── quiz.py
│   │   │   └── performance.py
│   │   ├── services
│   │   │   ├── ai_service.py
│   │   │   ├── quiz_service.py
│   │   │   └── user_service.py
│   │   ├── database
│   │   │   ├── client.py
│   │   │   └── schemas.py
│   │   └── core
│   │       └── config.py
│   ├── requirements.txt
│   └── README.md
├── frontend
│   ├── public
│   │   └── index.html
│   ├── src
│   │   ├── App.jsx
│   │   ├── index.jsx
│   │   ├── api
│   │   │   └── apiClient.js
│   │   ├── components
│   │   │   ├── DashboardCard.jsx
│   │   │   ├── QuizQuestion.jsx
│   │   │   └── PerformanceChart.jsx
│   │   ├── pages
│   │   │   ├── DashboardPage.jsx
│   │   │   ├── QuizPage.jsx
│   │   │   └── ResultPage.jsx
│   │   ├── styles
│   │   │   └── index.css
│   │   └── utils
│   │       └── helpers.js
│   ├── package.json
│   ├── tailwind.config.js
│   └── README.md
├── .gitignore
└── README.md
```

## Getting Started

### Backend Setup
1. Navigate to the `backend` directory.
2. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```
3. Run the FastAPI application:
   ```
   uvicorn app.main:app --reload
   ```

### Frontend Setup
1. Navigate to the `frontend` directory.
2. Install the required dependencies:
   ```
   npm install
   ```
3. Start the React application:
   ```
   npm start
   ```

## Contributing
Contributions are welcome! Please feel free to submit a pull request or open an issue for any enhancements or bug fixes.

## License
This project is licensed under the MIT License. See the LICENSE file for more details.