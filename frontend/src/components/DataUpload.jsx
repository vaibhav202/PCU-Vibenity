import React, { useState } from 'react';

const DataUpload = ({ onGenerate, goal, chartType, constraints, isGenerating }) => {
  const [data, setData] = useState(null);
  const [fileName, setFileName] = useState('');

  const handleFileChange = (e) => {
    const file = e.target.files[0];
    if (file) {
      setData(file);
      setFileName(file.name);
    }
  };

  const handleGenerate = () => {
    if (onGenerate) {
      onGenerate(data);
    }
  };

  return (
    <div className="w-full max-w-2xl mx-auto mt-8 bg-white rounded-lg shadow-lg p-6">
      <h2 className="text-2xl font-bold text-gray-800 mb-4">Generate Charts</h2>
      <p className="text-gray-600 mb-4">
        Upload your data file (CSV, Excel, or JSON) to generate charts automatically.
      </p>
      
      <div className="space-y-4">
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Upload Data File
          </label>
          <div className="flex items-center space-x-4">
            <label className="flex-1 cursor-pointer">
              <input
                type="file"
                accept=".csv,.xlsx,.xls,.json"
                onChange={handleFileChange}
                className="hidden"
                disabled={isGenerating}
              />
              <div className="border-2 border-dashed border-gray-300 rounded-lg p-4 text-center hover:border-primary-500 transition-colors">
                {fileName ? (
                  <p className="text-sm text-gray-700">{fileName}</p>
                ) : (
                  <p className="text-sm text-gray-500">Click to select file</p>
                )}
              </div>
            </label>
          </div>
        </div>

        <button
          onClick={handleGenerate}
          disabled={isGenerating || !data}
          className="w-full bg-green-600 text-white py-3 px-6 rounded-lg font-semibold hover:bg-green-700 focus:outline-none focus:ring-2 focus:ring-green-500 focus:ring-offset-2 disabled:opacity-50 disabled:cursor-not-allowed transition-colors"
        >
          {isGenerating ? 'Generating Charts...' : 'Generate Charts (PDF, XLSX, DOCX, PPTX)'}
        </button>
      </div>
    </div>
  );
};

export default DataUpload;

