import axios from 'axios';

const API_BASE_URL = 'http://localhost:8000';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// OCR endpoint - extract lab report values from image/PDF
export const uploadLabReport = async (file) => {
  const formData = new FormData();
  formData.append('file', file);
  
  const response = await axios.post(`${API_BASE_URL}/ocr`, formData, {
    headers: {
      'Content-Type': 'multipart/form-data',
    },
  });
  return response.data;
};

// Prediction endpoint - get diabetes risk prediction
export const getPrediction = async (data) => {
  const response = await api.post('/predict', data);
  return response.data;
};

// Trend analysis endpoint
export const analyzeTrend = async (glucoseReadings) => {
  const response = await api.post('/trend', { readings: glucoseReadings });
  return response.data;
};

// Meal plan generation endpoint
export const generateMealPlan = async (data) => {
  const response = await api.post('/meal-plan', data);
  return response.data;
};

// PDF generation endpoint
export const generatePDF = async (data) => {
  const response = await api.post('/pdf', data, {
    responseType: 'blob',
  });
  return response.data;
};

// Metrics endpoint for doctor mode
export const getMetrics = async () => {
  const response = await api.get('/metrics');
  return response.data;
};

export default api;

