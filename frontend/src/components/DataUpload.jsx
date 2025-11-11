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
    <div className="w-full max-w-2xl mx-auto mt-8 app-card p-6">
      <div className="flex items-center gap-2 mb-2">
        <span className="material-symbols-rounded text-primary-600 dark:text-primary-400">file_upload</span>
        <h2 className="text-2xl font-bold text-gray-800 dark:text-gray-100">Generate Charts</h2>
      </div>
      <p className="text-gray-600 dark:text-gray-300 mb-4">
        Upload your data file (CSV, Excel, or JSON) to generate charts automatically.
      </p>
      
      <div className="space-y-4">
        <div>
          <label className="block text-sm font-medium text-gray-700 dark:text-gray-200 mb-2">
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
              <div className="border-2 border-dashed border-gray-300 dark:border-gray-600 rounded-lg2 p-4 text-center hover:border-primary-500 transition-colors dark:hover:border-primary-400">
                {fileName ? (
                  <p className="text-sm text-gray-700 dark:text-gray-200">{fileName}</p>
                ) : (
                  <p className="text-sm text-gray-500 dark:text-gray-400">Click to select file</p>
                )}
              </div>
            </label>
          </div>
        </div>

        <button
          onClick={handleGenerate}
          disabled={isGenerating || !data}
          className="w-full app-button bg-green-600 hover:bg-green-700 text-white focus:ring-green-500 dark:focus:ring-green-400 disabled:opacity-50 disabled:cursor-not-allowed"
        >
          <span className="material-symbols-rounded mr-2">{isGenerating ? 'hourglass_top' : 'play_circle'}</span>
          {isGenerating ? 'Generating Charts...' : 'Generate Charts (PDF, XLSX, DOCX, PPTX)'}
        </button>
      </div>
    </div>
  );
};

export default DataUpload;

