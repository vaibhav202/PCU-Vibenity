import React from 'react';

const Recommendations = ({ recommendations }) => {
  if (!recommendations) return null;

  const { chartType, constraints } = recommendations;

  return (
    <div className="w-full max-w-4xl mx-auto mt-8 space-y-6">
      <div className="app-card p-6">
        <div className="flex items-center gap-2 mb-4">
          <span className="material-symbols-rounded text-primary-600 dark:text-primary-400">insights</span>
          <h2 className="text-2xl font-bold text-gray-800 dark:text-gray-100">Recommended Chart Type</h2>
        </div>
        <div className="bg-primary-50 dark:bg-primary-600/10 border-l-4 border-primary-500 p-4 rounded-md2">
          <p className="text-xl font-semibold text-primary-700 dark:text-primary-300">{chartType}</p>
        </div>
      </div>

      <div className="app-card p-6">
        <div className="flex items-center gap-2 mb-4">
          <span className="material-symbols-rounded text-primary-600 dark:text-primary-400">design_services</span>
          <h2 className="text-2xl font-bold text-gray-800 dark:text-gray-100">Design Constraints</h2>
        </div>
        <div className="grid md:grid-cols-3 gap-4">
          <div className="bg-gradient-to-br from-blue-50 to-blue-100 dark:from-surface-700 dark:to-surface-700 p-5 rounded-lg2 border border-blue-200 dark:border-gray-700">
            <h3 className="font-semibold text-blue-800 dark:text-blue-200 mb-2">Color Palette</h3>
            <p className="text-gray-700 dark:text-gray-200 text-sm">{constraints.colorPalette}</p>
            <div className="flex gap-2 mt-3">
              {constraints.colorPaletteColors?.map((color, idx) => (
                <div
                  key={idx}
                  className="w-8 h-8 rounded-full border-2 border-white dark:border-gray-800 shadow-sm"
                  style={{ backgroundColor: color }}
                  title={color}
                />
              ))}
            </div>
          </div>

          <div className="bg-gradient-to-br from-green-50 to-green-100 dark:from-surface-700 dark:to-surface-700 p-5 rounded-lg2 border border-green-200 dark:border-gray-700">
            <h3 className="font-semibold text-green-800 dark:text-green-200 mb-2">Axis Scale</h3>
            <p className="text-gray-700 dark:text-gray-200 text-sm">{constraints.axisScale}</p>
          </div>

          <div className="bg-gradient-to-br from-purple-50 to-purple-100 dark:from-surface-700 dark:to-surface-700 p-5 rounded-lg2 border border-purple-200 dark:border-gray-700">
            <h3 className="font-semibold text-purple-800 dark:text-purple-200 mb-2">Labeling Focus</h3>
            <p className="text-gray-700 dark:text-gray-200 text-sm">{constraints.labelingFocus}</p>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Recommendations;

