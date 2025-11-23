import { useState } from 'react';
import InputForm from '../components/InputForm';
import OcrUploader from '../components/OcrUploader';
import Gauge from '../components/Gauge';
import BarChart from '../components/BarChart';
import TrendChart from '../components/TrendChart';
import ModelComparison from '../components/ModelComparison';
import GlucoseStream from '../components/GlucoseStream';
import { getPrediction, generateMealPlan, generatePDF } from '../services/api';

const Home = () => {
  const [formData, setFormData] = useState(null);
  const [prediction, setPrediction] = useState(null);
  const [mealPlan, setMealPlan] = useState(null);
  const [loading, setLoading] = useState(false);
  const [mealPlanLoading, setMealPlanLoading] = useState(false);
  const [activeTab, setActiveTab] = useState('manual'); // 'manual' or 'ocr'

  const handleOcrData = (data) => {
    setFormData(data);
    setActiveTab('manual'); // Switch to manual tab to show extracted data
  };

  const handleFormSubmit = async (data) => {
    setFormData(data);
    setLoading(true);
    setPrediction(null);
    setMealPlan(null);

    try {
      const result = await getPrediction(data);
      setPrediction(result);
    } catch (error) {
      console.error('Prediction error:', error);
      alert('Failed to get prediction. Please ensure the backend is running.');
    } finally {
      setLoading(false);
    }
  };

  const handleGenerateMealPlan = async () => {
    if (!formData || !prediction) return;

    setMealPlanLoading(true);
    try {
      const result = await generateMealPlan({
        ...formData,
        risk_level: prediction.risk_label,
      });
      setMealPlan(result.meal_plan);
    } catch (error) {
      console.error('Meal plan error:', error);
      alert('Failed to generate meal plan. Please check your Gemini API key.');
    } finally {
      setMealPlanLoading(false);
    }
  };

  const handleDownloadPDF = async () => {
    if (!prediction) return;

    try {
      const pdfBlob = await generatePDF({
        input_data: formData,
        prediction: prediction,
        meal_plan: mealPlan,
      });

      // Create download link
      const url = window.URL.createObjectURL(pdfBlob);
      const link = document.createElement('a');
      link.href = url;
      link.download = `diabetes-report-${new Date().toISOString().split('T')[0]}.pdf`;
      document.body.appendChild(link);
      link.click();
      document.body.removeChild(link);
      window.URL.revokeObjectURL(url);
    } catch (error) {
      console.error('PDF generation error:', error);
      alert('Failed to generate PDF report.');
    }
  };

  return (
    <div className="home-page">
      <header className="page-header">
        <h1>🏥 AI Diabetes Detection & Meal Planner</h1>
        <p className="tagline">Advanced ML-powered diabetes risk assessment with personalized meal planning</p>
      </header>

      <div className="input-section">
        <div className="tabs">
          <button
            className={`tab ${activeTab === 'manual' ? 'active' : ''}`}
            onClick={() => setActiveTab('manual')}
          >
            📝 Manual Input
          </button>
          <button
            className={`tab ${activeTab === 'ocr' ? 'active' : ''}`}
            onClick={() => setActiveTab('ocr')}
          >
            📄 Upload Lab Report
          </button>
        </div>

        <div className="tab-content">
          {activeTab === 'manual' ? (
            <InputForm onSubmit={handleFormSubmit} initialData={formData} />
          ) : (
            <OcrUploader onDataExtracted={handleOcrData} />
          )}
        </div>
      </div>

      {loading && (
        <div className="loading-section">
          <div className="spinner"></div>
          <p>Analyzing with multiple ML models...</p>
        </div>
      )}

      {prediction && (
        <div className="results-section">
          <h2>Analysis Results</h2>

          {prediction.gestational_mode && (
            <div className="gestational-alert">
              <h3>🤰 Gestational Diabetes Assessment</h3>
              <div className="gestational-scores">
                <div className="score-card">
                  <div className="score-value">{prediction.mother_health_score}</div>
                  <div className="score-label">Mother Health Score</div>
                </div>
                <div className="score-card">
                  <div className="score-value">{prediction.baby_safety_score}</div>
                  <div className="score-label">Baby Safety Score</div>
                </div>
              </div>
            </div>
          )}

          <div className="results-grid">
            <div className="result-card">
              <Gauge score={prediction.risk_score} label={prediction.simple_explanation} />
            </div>

            <div className="result-card">
              <BarChart userData={formData} isPregnant={formData.pregnant} />
            </div>
          </div>

          <ModelComparison modelVotes={prediction.model_votes} />

          <div className="action-buttons">
            <button
              onClick={handleGenerateMealPlan}
              disabled={mealPlanLoading}
              className="btn-primary"
            >
              {mealPlanLoading ? 'Generating...' : '🍽️ Generate Meal Plan'}
            </button>
            <button onClick={handleDownloadPDF} className="btn-secondary">
              📄 Download PDF Report
            </button>
          </div>

          {mealPlan && (
            <div className="meal-plan-section">
              <h3>Personalized Meal Plan</h3>
              <div className="meal-plan-content">
                <pre>{mealPlan}</pre>
              </div>
            </div>
          )}
        </div>
      )}

      <div className="additional-features">
        <TrendChart />
        {formData && <GlucoseStream baseData={formData} />}
      </div>
    </div>
  );
};

export default Home;

