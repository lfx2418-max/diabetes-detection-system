import { useState, useEffect, useRef } from 'react';
import { getPrediction } from '../services/api';
import Gauge from './Gauge';

const GlucoseStream = ({ baseData }) => {
  const [isStreaming, setIsStreaming] = useState(false);
  const [currentGlucose, setCurrentGlucose] = useState(null);
  const [prediction, setPrediction] = useState(null);
  const [history, setHistory] = useState([]);
  const intervalRef = useRef(null);

  const generateRandomGlucose = () => {
    // Simulate realistic glucose fluctuations (80-180 mg/dL)
    return Math.floor(Math.random() * (180 - 80 + 1)) + 80;
  };

  const startStream = () => {
    setIsStreaming(true);
    setHistory([]);
    
    intervalRef.current = setInterval(async () => {
      const glucose = generateRandomGlucose();
      setCurrentGlucose(glucose);
      
      // Update history
      setHistory(prev => {
        const newHistory = [...prev, { time: new Date(), value: glucose }];
        return newHistory.slice(-20); // Keep last 20 readings
      });

      // Send to backend for prediction
      try {
        const data = {
          ...baseData,
          glucose_fasting: glucose,
          glucose_1hr: glucose + Math.floor(Math.random() * 20),
          glucose_2hr: glucose - Math.floor(Math.random() * 10),
        };
        
        const result = await getPrediction(data);
        setPrediction(result);
      } catch (error) {
        console.error('Prediction error:', error);
      }
    }, 2000); // Every 2 seconds
  };

  const stopStream = () => {
    setIsStreaming(false);
    if (intervalRef.current) {
      clearInterval(intervalRef.current);
      intervalRef.current = null;
    }
  };

  useEffect(() => {
    return () => {
      if (intervalRef.current) {
        clearInterval(intervalRef.current);
      }
    };
  }, []);

  return (
    <div className="glucose-stream">
      <h3>🩺 Wearable Glucose Monitor Simulation</h3>
      <p className="subtitle">Simulates continuous glucose monitoring from a wearable device</p>

      <div className="stream-controls">
        {!isStreaming ? (
          <button onClick={startStream} className="btn-primary">
            ▶️ Start Glucose Stream
          </button>
        ) : (
          <button onClick={stopStream} className="btn-danger">
            ⏹️ Stop Stream
          </button>
        )}
      </div>

      {isStreaming && (
        <div className="stream-display">
          <div className="current-reading">
            <div className="reading-value">
              <span className="glucose-number">{currentGlucose}</span>
              <span className="glucose-unit">mg/dL</span>
            </div>
            <div className="reading-label">Current Glucose</div>
            <div className="pulse-indicator">
              <span className="pulse-dot"></span>
              Live
            </div>
          </div>

          {prediction && (
            <div className="stream-prediction">
              <Gauge score={prediction.risk_score} label={prediction.risk_label} />
            </div>
          )}

          <div className="stream-history">
            <h4>Recent Readings</h4>
            <div className="history-list">
              {history.slice().reverse().slice(0, 10).map((reading, index) => (
                <div key={index} className="history-item">
                  <span className="history-time">
                    {reading.time.toLocaleTimeString()}
                  </span>
                  <span className="history-value">{reading.value} mg/dL</span>
                  <span className={`history-indicator ${
                    reading.value < 100 ? 'normal' : 
                    reading.value < 140 ? 'elevated' : 'high'
                  }`}>
                    {reading.value < 100 ? '✓' : reading.value < 140 ? '⚠' : '⚠️'}
                  </span>
                </div>
              ))}
            </div>
          </div>
        </div>
      )}

      {!isStreaming && history.length > 0 && (
        <div className="stream-summary">
          <h4>Session Summary</h4>
          <p>Total readings: {history.length}</p>
          <p>Average glucose: {Math.round(history.reduce((sum, r) => sum + r.value, 0) / history.length)} mg/dL</p>
        </div>
      )}
    </div>
  );
};

export default GlucoseStream;

