import axios from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:3001';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const analyzeGoal = async (goal) => {
  try {
    const response = await api.post('/api/analyze-goal', { goal });
    return response.data;
  } catch (error) {
    console.error('Error analyzing goal:', error);
    throw error;
  }
};

export const generateCharts = async (goal, data, chartType, constraints) => {
  try {
    const formData = new FormData();
    formData.append('goal', goal);
    formData.append('chartType', chartType);
    formData.append('constraints', JSON.stringify(constraints));
    
    if (data) {
      formData.append('data', data);
    }

    const response = await api.post('/api/generate-charts', formData, {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
      responseType: 'blob',
    });
    
    return response.data;
  } catch (error) {
    console.error('Error generating charts:', error);
    throw error;
  }
};

export default api;

