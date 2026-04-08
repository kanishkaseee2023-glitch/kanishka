export const calculateScorePercentage = (score, totalQuestions) => {
    if (totalQuestions === 0) return 0;
    return (score / totalQuestions) * 100;
};

export const getDifficultyLevel = (score) => {
    if (score < 50) return 'Easy';
    if (score >= 50 && score <= 80) return 'Medium';
    return 'Hard';
};

export const formatTime = (timeInSeconds) => {
    const minutes = Math.floor(timeInSeconds / 60);
    const seconds = timeInSeconds % 60;
    return `${minutes}m ${seconds}s`;
};

export const generateRandomId = () => {
    return Math.random().toString(36).substr(2, 9);
};