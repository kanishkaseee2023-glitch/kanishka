import axios from 'axios';

const apiClient = axios.create({
    baseURL: 'http://localhost:8000/api', // Adjust the base URL as needed
    headers: {
        'Content-Type': 'application/json',
    },
});

// User Profile API
export const createUser = async (userData) => {
    const response = await apiClient.post('/users', userData);
    return response.data;
};

export const getUserProfile = async (userId) => {
    const response = await apiClient.get(`/users/${userId}`);
    return response.data;
};

export const updateUserProfile = async (userId, updates) => {
    const response = await apiClient.put(`/users/${userId}`, updates);
    return response.data;
};

// Quiz Generation API
export const generateQuiz = async (topic, difficulty, learningStyle) => {
    const response = await apiClient.post('/generate-quiz', {
        topic,
        difficulty,
        learning_style: learningStyle,
    });
    return response.data;
};

// Performance Tracking API
export const trackPerformance = async (performanceData) => {
    const response = await apiClient.post('/performance', performanceData);
    return response.data;
};

export const getPerformanceData = async (userId) => {
    const response = await apiClient.get(`/performance/${userId}`);
    return response.data;
};

export default apiClient;