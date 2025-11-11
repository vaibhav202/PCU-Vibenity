import React, { useEffect, useState } from 'react'
import GoalInput from './components/GoalInput.jsx'
import Recommendations from './components/Recommendations.jsx'
import DataUpload from './components/DataUpload.jsx'
import { analyzeGoal, generateCharts } from './services/api.js'

function App() {
  const [recommendations, setRecommendations] = useState(null);
  const [goal, setGoal] = useState('');
  const [isGenerating, setIsGenerating] = useState(false);
  const [theme, setTheme] = useState('light');

  useEffect(() => {
    const stored = localStorage.getItem('theme');
    const prefersDark = window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches;
    const next = stored || (prefersDark ? 'dark' : 'light');
    setTheme(next);
  }, []);

  useEffect(() => {
    if (theme === 'dark') {
      document.documentElement.classList.add('dark');
    } else {
      document.documentElement.classList.remove('dark');
    }
    localStorage.setItem('theme', theme);
  }, [theme]);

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
    <div className="min-h-screen app-surface transition-colors">
      {/* Top App Bar */}
      <div className="sticky top-0 z-10">
        <div className="backdrop-blur bg-white/70 dark:bg-surface-800/70 border-b border-gray-200/60 dark:border-gray-800/60">
          <div className="container mx-auto px-4 py-3 flex items-center justify-between">
            <div className="flex items-center gap-3">
              <span className="material-symbols-rounded text-primary-600 dark:text-primary-400">equalizer</span>
              <span className="text-2xl font-bold text-gray-800 dark:text-gray-100">Vibenity</span>
            </div>
            <div className="flex items-center gap-2">
              <button
                aria-label="Toggle theme"
                onClick={() => setTheme(theme === 'dark' ? 'light' : 'dark')}
                className="app-button bg-transparent border border-gray-200 dark:border-gray-700 text-gray-700 dark:text-gray-200 hover:bg-gray-100/60 dark:hover:bg-surface-700"
              >
                <span className="material-symbols-rounded">
                  {theme === 'dark' ? 'light_mode' : 'dark_mode'}
                </span>
              </button>
            </div>
          </div>
        </div>
      </div>

      <div className="container mx-auto px-4 py-10">
        <header className="text-center mb-10">
          <h1 className="text-4xl font-bold text-gray-800 dark:text-gray-100 mb-2">Tell your data story</h1>
          <p className="text-base text-gray-600 dark:text-gray-300">
            Intelligent recommendations with polished, accessible visuals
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

