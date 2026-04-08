import React from 'react';
import { BrowserRouter as Router, Route, Switch } from 'react-router-dom';
import DashboardPage from './pages/DashboardPage';
import QuizPage from './pages/QuizPage';
import ResultPage from './pages/ResultPage';

const App = () => {
  return (
    <Router>
      <div className="app">
        <Switch>
          <Route path="/" exact component={DashboardPage} />
          <Route path="/quiz" component={QuizPage} />
          <Route path="/result" component={ResultPage} />
        </Switch>
      </div>
    </Router>
  );
};

export default App;