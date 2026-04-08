import React from 'react';

const QuizQuestion = ({ question, options, onAnswer }) => {
    return (
        <div className="quiz-question">
            <h2 className="text-xl font-bold mb-4">{question}</h2>
            <div className="options">
                {options.map((option, index) => (
                    <button
                        key={index}
                        className="option-button bg-blue-500 text-white p-2 rounded-md hover:bg-blue-600"
                        onClick={() => onAnswer(option)}
                    >
                        {option}
                    </button>
                ))}
            </div>
        </div>
    );
};

export default QuizQuestion;