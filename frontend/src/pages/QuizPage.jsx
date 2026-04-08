import React, { useEffect, useState } from 'react';
import QuizQuestion from '../components/QuizQuestion';
import { fetchQuiz } from '../api/apiClient';

const QuizPage = () => {
    const [quizData, setQuizData] = useState([]);
    const [currentQuestionIndex, setCurrentQuestionIndex] = useState(0);
    const [userAnswers, setUserAnswers] = useState([]);
    const [score, setScore] = useState(0);
    const [isQuizCompleted, setIsQuizCompleted] = useState(false);

    useEffect(() => {
        const loadQuiz = async () => {
            const data = await fetchQuiz('math', 'medium', 'visual'); // Example parameters
            setQuizData(data);
        };
        loadQuiz();
    }, []);

    const handleAnswer = (selectedOption) => {
        const currentQuestion = quizData[currentQuestionIndex];
        const isCorrect = selectedOption === currentQuestion.correctAnswer;

        setUserAnswers([...userAnswers, selectedOption]);
        if (isCorrect) {
            setScore(score + 1);
        }

        if (currentQuestionIndex < quizData.length - 1) {
            setCurrentQuestionIndex(currentQuestionIndex + 1);
        } else {
            setIsQuizCompleted(true);
        }
    };

    const renderQuiz = () => {
        if (isQuizCompleted) {
            return (
                <div>
                    <h2>Your Score: {score} / {quizData.length}</h2>
                    {/* Add suggestions for improvement here */}
                </div>
            );
        }

        const currentQuestion = quizData[currentQuestionIndex];
        return (
            <QuizQuestion
                question={currentQuestion.question}
                options={currentQuestion.options}
                onAnswer={handleAnswer}
            />
        );
    };

    return (
        <div className="quiz-page">
            <h1 className="text-2xl font-bold mb-4">Quiz</h1>
            {renderQuiz()}
        </div>
    );
};

export default QuizPage;