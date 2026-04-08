import React, { useEffect, useState } from 'react';
import DashboardCard from '../components/DashboardCard';
import PerformanceChart from '../components/PerformanceChart';
import { fetchUserProgress } from '../api/apiClient';

const DashboardPage = () => {
    const [userProgress, setUserProgress] = useState(null);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(null);

    useEffect(() => {
        const getUserProgress = async () => {
            try {
                const data = await fetchUserProgress();
                setUserProgress(data);
            } catch (err) {
                setError('Failed to fetch user progress');
            } finally {
                setLoading(false);
            }
        };

        getUserProgress();
    }, []);

    if (loading) return <div>Loading...</div>;
    if (error) return <div>{error}</div>;

    return (
        <div className="p-4">
            <h1 className="text-2xl font-bold mb-4">Dashboard</h1>
            <DashboardCard progress={userProgress} />
            <PerformanceChart performanceData={userProgress.performance} />
        </div>
    );
};

export default DashboardPage;