import React, { useState } from 'react';

const GoalInput = ({ onAnalyze }) => {
  const [goal, setGoal] = useState('');
  const [isLoading, setIsLoading] = useState(false);

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!goal.trim()) return;
    
    setIsLoading(true);
    try {
      await onAnalyze(goal);
    } catch (error) {
      console.error('Error:', error);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="w-full max-w-2xl mx-auto">
      <div className="app-card p-6">
        <form onSubmit={handleSubmit} className="space-y-4">
          <div className="flex items-center gap-2 mb-2">
            <span className="material-symbols-rounded text-primary-600 dark:text-primary-400">target</span>
            <h2 className="text-lg font-semibold text-gray-800 dark:text-gray-100">Enter Your Data Goal</h2>
          </div>
          <div>
            <label htmlFor="goal" className="sr-only">
              Data Goal
            </label>
            <textarea
              id="goal"
              value={goal}
              onChange={(e) => setGoal(e.target.value)}
              placeholder="e.g., Show comparative sales across regions; Highlight growth trend over 5 years"
              className="app-input resize-none"
              rows="4"
              disabled={isLoading}
            />
          </div>
          <button
            type="submit"
            disabled={isLoading || !goal.trim()}
            className="app-button-primary w-full disabled:opacity-50 disabled:cursor-not-allowed"
          >
            <span className="material-symbols-rounded mr-2">auto_awesome</span>
            {isLoading ? 'Analyzing...' : 'Analyze Goal'}
          </button>
        </form>
      </div>
    </div>
  );
};

export default GoalInput;

