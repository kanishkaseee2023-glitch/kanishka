import React from 'react';
import { useLocation } from 'react-router-dom';

const ResultPage = () => {
    const location = useLocation();
    const { score, suggestions } = location.state || { score: 0, suggestions: [] };

    return (
        <div className="flex flex-col items-center justify-center min-h-screen bg-gray-100">
            <h1 className="text-4xl font-bold mb-4">Your Results</h1>
            <p className="text-2xl mb-2">Score: {score}</p>
            <h2 className="text-xl font-semibold mb-2">Suggestions for Improvement:</h2>
            <ul className="list-disc list-inside">
                {suggestions.map((suggestion, index) => (
                    <li key={index} className="mb-1">{suggestion}</li>
                ))}
            </ul>
            <button className="mt-4 px-4 py-2 bg-blue-500 text-white rounded hover:bg-blue-600">
                Go Back to Dashboard
            </button>
        </div>
    );
};

export default ResultPage;