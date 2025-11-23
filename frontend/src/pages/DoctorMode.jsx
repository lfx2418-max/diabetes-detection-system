import { useState, useEffect } from 'react';
import { getMetrics } from '../services/api';
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  BarElement,
  Title,
  Tooltip,
  Legend,
  ArcElement,
} from 'chart.js';
import { Bar, Doughnut } from 'react-chartjs-2';

ChartJS.register(
  CategoryScale,
  LinearScale,
  BarElement,
  Title,
  Tooltip,
  Legend,
  ArcElement
);

const DoctorMode = () => {
  const [metrics, setMetrics] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchMetrics();
  }, []);

  const fetchMetrics = async () => {
    try {
      const data = await getMetrics();
      setMetrics(data);
    } catch (error) {
      console.error('Failed to fetch metrics:', error);
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return (
      <div className="loading-section">
        <div className="spinner"></div>
        <p>Loading metrics...</p>
      </div>
    );
  }

  if (!metrics) {
    return (
      <div className="error-section">
        <p>Failed to load metrics. Please ensure the backend is running.</p>
      </div>
    );
  }

  const confusionMatrixData = {
    labels: ['Predicted Low', 'Predicted Medium', 'Predicted High'],
    datasets: [
      {
        label: 'Actual Low',
        data: metrics.confusion_matrix?.[0] || [0, 0, 0],
        backgroundColor: 'rgba(16, 185, 129, 0.8)',
      },
      {
        label: 'Actual Medium',
        data: metrics.confusion_matrix?.[1] || [0, 0, 0],
        backgroundColor: 'rgba(245, 158, 11, 0.8)',
      },
      {
        label: 'Actual High',
        data: metrics.confusion_matrix?.[2] || [0, 0, 0],
        backgroundColor: 'rgba(239, 68, 68, 0.8)',
      },
    ],
  };

  const accuracyData = {
    labels: ['Random Forest', 'Logistic Regression', 'KNN', 'SVM'],
    datasets: [
      {
        label: 'Accuracy (%)',
        data: [
          metrics.model_accuracies?.random_forest || 0,
          metrics.model_accuracies?.logistic_regression || 0,
          metrics.model_accuracies?.knn || 0,
          metrics.model_accuracies?.svm || 0,
        ],
        backgroundColor: [
          'rgba(59, 130, 246, 0.8)',
          'rgba(16, 185, 129, 0.8)',
          'rgba(245, 158, 11, 0.8)',
          'rgba(139, 92, 246, 0.8)',
        ],
      },
    ],
  };

  return (
    <div className="doctor-mode">
      <header className="page-header">
        <h1>👨‍⚕️ Doctor Mode - Model Performance Metrics</h1>
        <p className="tagline">Detailed analytics and model performance statistics</p>
      </header>

      <div className="metrics-grid">
        <div className="metric-card">
          <h3>Overall Accuracy</h3>
          <div className="metric-value">{(metrics.overall_accuracy * 100).toFixed(2)}%</div>
        </div>

        <div className="metric-card">
          <h3>Precision</h3>
          <div className="metric-value">{(metrics.precision * 100).toFixed(2)}%</div>
        </div>

        <div className="metric-card">
          <h3>Recall</h3>
          <div className="metric-value">{(metrics.recall * 100).toFixed(2)}%</div>
        </div>

        <div className="metric-card">
          <h3>F1 Score</h3>
          <div className="metric-value">{(metrics.f1_score * 100).toFixed(2)}%</div>
        </div>
      </div>

      <div className="charts-section">
        <div className="chart-card">
          <h3>Model Accuracy Comparison</h3>
          <Bar
            data={accuracyData}
            options={{
              responsive: true,
              plugins: {
                legend: { display: false },
                title: { display: false },
              },
              scales: {
                y: {
                  beginAtZero: true,
                  max: 100,
                  title: { display: true, text: 'Accuracy (%)' },
                },
              },
            }}
          />
        </div>

        <div className="chart-card">
          <h3>Confusion Matrix</h3>
          <Bar
            data={confusionMatrixData}
            options={{
              responsive: true,
              plugins: {
                legend: { position: 'top' },
              },
              scales: {
                y: {
                  beginAtZero: true,
                  title: { display: true, text: 'Count' },
                },
              },
            }}
          />
        </div>
      </div>

      <div className="dataset-info">
        <h3>Dataset Information</h3>
        <p><strong>Training Samples:</strong> {metrics.training_samples || 'N/A'}</p>
        <p><strong>Testing Samples:</strong> {metrics.testing_samples || 'N/A'}</p>
        <p><strong>Features Used:</strong> Age, BMI, Glucose Levels, Blood Pressure, Pregnancies</p>
        <p><strong>Models:</strong> Random Forest, Logistic Regression, KNN, SVM</p>
      </div>
    </div>
  );
};

export default DoctorMode;

