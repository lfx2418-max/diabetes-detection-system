import { Chart as ChartJS, ArcElement, Tooltip, Legend } from 'chart.js';
import { Doughnut } from 'react-chartjs-2';

ChartJS.register(ArcElement, Tooltip, Legend);

const Gauge = ({ score, label }) => {
  const getRiskColor = (score) => {
    if (score < 33) return '#10b981'; // Green - Low risk
    if (score < 66) return '#f59e0b'; // Orange - Medium risk
    return '#ef4444'; // Red - High risk
  };

  const getRiskLevel = (score) => {
    if (score < 33) return 'Low Risk';
    if (score < 66) return 'Medium Risk';
    return 'High Risk';
  };

  const data = {
    datasets: [
      {
        data: [score, 100 - score],
        backgroundColor: [getRiskColor(score), '#e5e7eb'],
        borderWidth: 0,
        circumference: 180,
        rotation: 270,
      },
    ],
  };

  const options = {
    responsive: true,
    maintainAspectRatio: true,
    plugins: {
      legend: {
        display: false,
      },
      tooltip: {
        enabled: false,
      },
    },
    cutout: '75%',
  };

  return (
    <div className="gauge-container">
      <div className="gauge-chart">
        <Doughnut data={data} options={options} />
        <div className="gauge-center">
          <div className="gauge-score">{Math.round(score)}</div>
          <div className="gauge-label">Risk Score</div>
        </div>
      </div>
      <div className="gauge-info">
        <h3 style={{ color: getRiskColor(score) }}>{getRiskLevel(score)}</h3>
        {label && <p>{label}</p>}
      </div>
    </div>
  );
};

export default Gauge;

