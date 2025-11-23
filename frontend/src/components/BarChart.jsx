import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  BarElement,
  Title,
  Tooltip,
  Legend,
} from 'chart.js';
import { Bar } from 'react-chartjs-2';

ChartJS.register(
  CategoryScale,
  LinearScale,
  BarElement,
  Title,
  Tooltip,
  Legend
);

const BarChart = ({ userData, isPregnant }) => {
  // Normal ranges
  const normalRanges = {
    glucose_fasting: isPregnant ? 95 : 100,
    glucose_1hr: isPregnant ? 140 : 180,
    glucose_2hr: isPregnant ? 120 : 140,
    blood_pressure: 120,
    bmi: 25,
  };

  const labels = [
    'Fasting Glucose',
    '1-Hour Glucose',
    '2-Hour Glucose',
    'Blood Pressure',
    'BMI',
  ];

  const userValues = [
    userData.glucose_fasting || 0,
    userData.glucose_1hr || 0,
    userData.glucose_2hr || 0,
    userData.blood_pressure || 0,
    userData.bmi || 0,
  ];

  const normalValues = [
    normalRanges.glucose_fasting,
    normalRanges.glucose_1hr,
    normalRanges.glucose_2hr,
    normalRanges.blood_pressure,
    normalRanges.bmi,
  ];

  const data = {
    labels,
    datasets: [
      {
        label: 'Your Values',
        data: userValues,
        backgroundColor: 'rgba(59, 130, 246, 0.8)',
        borderColor: 'rgba(59, 130, 246, 1)',
        borderWidth: 1,
      },
      {
        label: isPregnant ? 'Pregnancy Safe Limit' : 'Normal Range',
        data: normalValues,
        backgroundColor: 'rgba(16, 185, 129, 0.8)',
        borderColor: 'rgba(16, 185, 129, 1)',
        borderWidth: 1,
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
        text: isPregnant 
          ? 'Your Values vs Pregnancy Safe Limits' 
          : 'Your Values vs Normal Range',
        font: {
          size: 16,
        },
      },
      tooltip: {
        callbacks: {
          label: function(context) {
            let label = context.dataset.label || '';
            if (label) {
              label += ': ';
            }
            label += Math.round(context.parsed.y * 100) / 100;
            
            // Add units
            const index = context.dataIndex;
            if (index < 3) {
              label += ' mg/dL';
            } else if (index === 3) {
              label += ' mmHg';
            }
            return label;
          }
        }
      }
    },
    scales: {
      y: {
        beginAtZero: true,
        title: {
          display: true,
          text: 'Value',
        },
      },
    },
  };

  return (
    <div className="bar-chart-container">
      <Bar data={data} options={options} />
    </div>
  );
};

export default BarChart;

