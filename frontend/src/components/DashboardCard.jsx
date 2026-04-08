import React from 'react';

const DashboardCard = ({ title, value, description }) => {
    return (
        <div className="bg-white shadow-md rounded-lg p-4 m-2">
            <h2 className="text-xl font-semibold">{title}</h2>
            <p className="text-2xl font-bold">{value}</p>
            <p className="text-gray-600">{description}</p>
        </div>
    );
};

export default DashboardCard;