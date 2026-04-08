import React from 'react';
import { Line } from 'react-chartjs-2';

const PerformanceChart = ({ performanceData }) => {
    const data = {
        labels: performanceData.map(item => item.date),
        datasets: [
            {
                label: 'Score',
                data: performanceData.map(item => item.score),
                fill: false,
                backgroundColor: 'rgba(75,192,192,0.4)',
                borderColor: 'rgba(75,192,192,1)',
            },
            {
                label: 'Time Taken (seconds)',
                data: performanceData.map(item => item.timeTaken),
                fill: false,
                backgroundColor: 'rgba(255,99,132,0.4)',
                borderColor: 'rgba(255,99,132,1)',
            },
        ],
    };

    const options = {
        responsive: true,
        scales: {
            y: {
                beginAtZero: true,
            },
        },
    };

    return (
        <div className="performance-chart">
            <h2 className="text-lg font-bold mb-4">Performance Analytics</h2>
            <Line data={data} options={options} />
        </div>
    );
};

export default PerformanceChart;