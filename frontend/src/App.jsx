import React, { useState } from 'react'
import GoalInput from './components/GoalInput.jsx'
import Recommendations from './components/Recommendations.jsx'
import DataUpload from './components/DataUpload.jsx'
import { analyzeGoal, generateCharts } from './services/api.js'

function App() {
  const [recommendations, setRecommendations] = useState(null);
  const [goal, setGoal] = useState('');
  const [isGenerating, setIsGenerating] = useState(false);

  const handleAnalyze = async (userGoal) => {
    try {
      setGoal(userGoal);
      const result = await analyzeGoal(userGoal);
      setRecommendations(result);
    } catch (error) {
      alert('Error analyzing goal. Please try again.');
      console.error(error);
    }
  };

  const handleGenerate = async (data) => {
    if (!recommendations) return;

    setIsGenerating(true);
    try {
      const blob = await generateCharts(
        goal,
        data,
        recommendations.chartType,
        recommendations.constraints
      );

      // Create download link
      const url = window.URL.createObjectURL(blob);
      const link = document.createElement('a');
      link.href = url;
      link.download = 'vibenity-charts.zip';
      document.body.appendChild(link);
      link.click();
      document.body.removeChild(link);
      window.URL.revokeObjectURL(url);

      alert('Charts generated successfully! Check your downloads folder.');
    } catch (error) {
      alert('Error generating charts. Please try again.');
      console.error(error);
    } finally {
      setIsGenerating(false);
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-gray-50 to-gray-100">
      <div className="container mx-auto px-4 py-12">
        <header className="text-center mb-12">
          <h1 className="text-5xl font-bold text-gray-800 mb-4">
            Vibenity
          </h1>
          <p className="text-xl text-gray-600">
            Intelligent Data Visualization Recommendation System
          </p>
        </header>

        <GoalInput onAnalyze={handleAnalyze} />

        {recommendations && (
          <>
            <Recommendations recommendations={recommendations} />
            <DataUpload
              onGenerate={handleGenerate}
              goal={goal}
              chartType={recommendations.chartType}
              constraints={recommendations.constraints}
              isGenerating={isGenerating}
            />
          </>
        )}
      </div>
    </div>
  );
}

export default App;

