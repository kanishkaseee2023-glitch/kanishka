# Frontend Adaptive Learning Platform

This is the frontend part of the Adaptive Learning Platform built using React.js and Tailwind CSS. The frontend interacts with the FastAPI backend to provide a seamless learning experience.

## Project Structure

```
frontend/
├── public/
│   └── index.html          # Main HTML file
├── src/
│   ├── App.jsx             # Main application component
│   ├── index.jsx           # Entry point for React application
│   ├── api/
│   │   └── apiClient.js    # API client for backend interactions
│   ├── components/
│   │   ├── DashboardCard.jsx # Component for user progress display
│   │   ├── QuizQuestion.jsx   # Component for quiz questions
│   │   └── PerformanceChart.jsx # Component for performance analytics
│   ├── pages/
│   │   ├── DashboardPage.jsx  # Dashboard page component
│   │   ├── QuizPage.jsx       # Quiz page component
│   │   └── ResultPage.jsx     # Result page component
│   ├── styles/
│   │   └── index.css          # Global styles and Tailwind CSS configurations
│   └── utils/
│       └── helpers.js         # Utility functions
├── package.json               # npm configuration file
├── tailwind.config.js         # Tailwind CSS configuration
└── README.md                  # Frontend documentation
```

## Getting Started

### Prerequisites

- Node.js (version 14 or higher)
- npm (Node Package Manager)

### Installation

1. Clone the repository:
   ```
   git clone <repository-url>
   cd adaptive-learning-platform/frontend
   ```

2. Install dependencies:
   ```
   npm install
   ```

### Running the Application

To start the development server, run:
```
npm start
```

This will launch the application in your default web browser at `http://localhost:3000`.

### Building for Production

To create a production build, run:
```
npm run build
```

This will generate a `build` directory with the production-ready files.

### API Integration

The frontend communicates with the backend FastAPI application. Ensure the backend is running and accessible for the frontend to function correctly.

### Contributing

Feel free to submit issues or pull requests for improvements or bug fixes.

### License

This project is licensed under the MIT License. See the LICENSE file for details.