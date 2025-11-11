import React from 'react';

const Recommendations = ({ recommendations }) => {
  if (!recommendations) return null;

  const { chartType, constraints } = recommendations;

  return (
    <div className="w-full max-w-4xl mx-auto mt-8 space-y-6">
      <div className="bg-white rounded-lg shadow-lg p-6">
        <h2 className="text-2xl font-bold text-gray-800 mb-4">Recommended Chart Type</h2>
        <div className="bg-primary-50 border-l-4 border-primary-500 p-4 rounded">
          <p className="text-xl font-semibold text-primary-700">{chartType}</p>
        </div>
      </div>

      <div className="bg-white rounded-lg shadow-lg p-6">
        <h2 className="text-2xl font-bold text-gray-800 mb-4">Design Constraints</h2>
        <div className="grid md:grid-cols-3 gap-4">
          <div className="bg-gradient-to-br from-blue-50 to-blue-100 p-5 rounded-lg border border-blue-200">
            <h3 className="font-semibold text-blue-800 mb-2">Color Palette</h3>
            <p className="text-gray-700 text-sm">{constraints.colorPalette}</p>
            <div className="flex gap-2 mt-3">
              {constraints.colorPaletteColors?.map((color, idx) => (
                <div
                  key={idx}
                  className="w-8 h-8 rounded-full border-2 border-white shadow-sm"
                  style={{ backgroundColor: color }}
                  title={color}
                />
              ))}
            </div>
          </div>

          <div className="bg-gradient-to-br from-green-50 to-green-100 p-5 rounded-lg border border-green-200">
            <h3 className="font-semibold text-green-800 mb-2">Axis Scale</h3>
            <p className="text-gray-700 text-sm">{constraints.axisScale}</p>
          </div>

          <div className="bg-gradient-to-br from-purple-50 to-purple-100 p-5 rounded-lg border border-purple-200">
            <h3 className="font-semibold text-purple-800 mb-2">Labeling Focus</h3>
            <p className="text-gray-700 text-sm">{constraints.labelingFocus}</p>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Recommendations;

