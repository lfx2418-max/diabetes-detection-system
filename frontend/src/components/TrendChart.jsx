import { useState } from 'react';
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  Title,
  Tooltip,
  Legend,
} from 'chart.js';
import { Line } from 'react-chartjs-2';
import { analyzeTrend } from '../services/api';

ChartJS.register(
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  Title,
  Tooltip,
  Legend
);

const TrendChart = () => {
  const [readings, setReadings] = useState([]);
  const [newReading, setNewReading] = useState('');
  const [trendAnalysis, setTrendAnalysis] = useState(null);

  const addReading = async () => {
    if (newReading && !isNaN(newReading)) {
      const updatedReadings = [...readings, parseFloat(newReading)];
      setReadings(updatedReadings);
      setNewReading('');

      // Analyze trend if we have at least 3 readings
      if (updatedReadings.length >= 3) {
        try {
          const result = await analyzeTrend(updatedReadings);
          setTrendAnalysis(result.trend);
        } catch (error) {
          console.error('Trend analysis error:', error);
        }
      }
    }
  };

  const clearReadings = () => {
    setReadings([]);
    setTrendAnalysis(null);
  };

  const data = {
    labels: readings.map((_, index) => `Reading ${index + 1}`),
    datasets: [
      {
        label: 'Glucose Level (mg/dL)',
        data: readings,
        borderColor: 'rgb(59, 130, 246)',
        backgroundColor: 'rgba(59, 130, 246, 0.5)',
        tension: 0.3,
      },
      {
        label: 'Normal Range (Upper)',
        data: readings.map(() => 140),
        borderColor: 'rgba(16, 185, 129, 0.5)',
        backgroundColor: 'rgba(16, 185, 129, 0.1)',
        borderDash: [5, 5],
        pointRadius: 0,
      },
      {
        label: 'Normal Range (Lower)',
        data: readings.map(() => 70),
        borderColor: 'rgba(16, 185, 129, 0.5)',
        backgroundColor: 'rgba(16, 185, 129, 0.1)',
        borderDash: [5, 5],
        pointRadius: 0,
      },
    ],
  };

  const options = {
    responsive: true,
    maintainAspectRatio: false,
    plugins: {
      legend: {
        position: 'top',
      },
      title: {
        display: true,
        text: 'Glucose Trend Analysis',
        font: {
          size: 16,
        },
      },
    },
    scales: {
      y: {
        beginAtZero: false,
        min: 50,
        max: 250,
        title: {
          display: true,
          text: 'Glucose (mg/dL)',
        },
      },
    },
  };

  const getTrendColor = (trend) => {
    if (trend === 'Decreasing') return '#10b981';
    if (trend === 'Increasing') return '#ef4444';
    return '#6b7280';
  };

  return (
    <div className="trend-chart-container">
      <h3>Historical Glucose Tracking</h3>
      
      <div className="trend-input">
        <input
          type="number"
          value={newReading}
          onChange={(e) => setNewReading(e.target.value)}
          placeholder="Enter glucose reading (mg/dL)"
          min="50"
          max="400"
        />
        <button onClick={addReading} className="btn-primary">
          Add Reading
        </button>
        {readings.length > 0 && (
          <button onClick={clearReadings} className="btn-secondary">
            Clear All
          </button>
        )}
      </div>

      {trendAnalysis && (
        <div className="trend-analysis" style={{ borderColor: getTrendColor(trendAnalysis) }}>
          <strong>Trend:</strong> <span style={{ color: getTrendColor(trendAnalysis) }}>
            {trendAnalysis}
          </span>
        </div>
      )}

      {readings.length > 0 ? (
        <div className="chart-wrapper">
          <Line data={data} options={options} />
        </div>
      ) : (
        <div className="empty-state">
          <p>Add glucose readings to see trend analysis</p>
        </div>
      )}
    </div>
  );
};

export default TrendChart;

