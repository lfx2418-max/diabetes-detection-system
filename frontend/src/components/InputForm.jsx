import { useState } from 'react';

const InputForm = ({ onSubmit, initialData }) => {
  const [formData, setFormData] = useState({
    age: initialData?.age || '',
    bmi: initialData?.bmi || '',
    glucose_fasting: initialData?.glucose_fasting || '',
    glucose_1hr: initialData?.glucose_1hr || '',
    glucose_2hr: initialData?.glucose_2hr || '',
    blood_pressure: initialData?.blood_pressure || '',
    pregnancies: initialData?.pregnancies || '',
    pregnant: initialData?.pregnant || false,
  });

  const handleChange = (e) => {
    const { name, value, type, checked } = e.target;
    setFormData({
      ...formData,
      [name]: type === 'checkbox' ? checked : value,
    });
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    onSubmit(formData);
  };

  return (
    <form onSubmit={handleSubmit} className="input-form">
      <h2>Patient Information</h2>
      
      <div className="form-grid">
        <div className="form-group">
          <label htmlFor="age">Age</label>
          <input
            type="number"
            id="age"
            name="age"
            value={formData.age}
            onChange={handleChange}
            required
            min="1"
            max="120"
          />
        </div>

        <div className="form-group">
          <label htmlFor="bmi">BMI</label>
          <input
            type="number"
            id="bmi"
            name="bmi"
            value={formData.bmi}
            onChange={handleChange}
            required
            step="0.1"
            min="10"
            max="60"
          />
        </div>

        <div className="form-group">
          <label htmlFor="glucose_fasting">Fasting Glucose (mg/dL)</label>
          <input
            type="number"
            id="glucose_fasting"
            name="glucose_fasting"
            value={formData.glucose_fasting}
            onChange={handleChange}
            required
            min="50"
            max="300"
          />
        </div>

        <div className="form-group">
          <label htmlFor="glucose_1hr">1-Hour Glucose (mg/dL)</label>
          <input
            type="number"
            id="glucose_1hr"
            name="glucose_1hr"
            value={formData.glucose_1hr}
            onChange={handleChange}
            min="50"
            max="400"
          />
        </div>

        <div className="form-group">
          <label htmlFor="glucose_2hr">2-Hour Glucose (mg/dL)</label>
          <input
            type="number"
            id="glucose_2hr"
            name="glucose_2hr"
            value={formData.glucose_2hr}
            onChange={handleChange}
            min="50"
            max="400"
          />
        </div>

        <div className="form-group">
          <label htmlFor="blood_pressure">Blood Pressure (mmHg)</label>
          <input
            type="number"
            id="blood_pressure"
            name="blood_pressure"
            value={formData.blood_pressure}
            onChange={handleChange}
            required
            min="60"
            max="200"
          />
        </div>

        <div className="form-group">
          <label htmlFor="pregnancies">Number of Pregnancies</label>
          <input
            type="number"
            id="pregnancies"
            name="pregnancies"
            value={formData.pregnancies}
            onChange={handleChange}
            required
            min="0"
            max="20"
          />
        </div>

        <div className="form-group checkbox-group">
          <label htmlFor="pregnant">
            <input
              type="checkbox"
              id="pregnant"
              name="pregnant"
              checked={formData.pregnant}
              onChange={handleChange}
            />
            Currently Pregnant
          </label>
        </div>
      </div>

      <button type="submit" className="btn-primary">
        Analyze Risk
      </button>
    </form>
  );
};

export default InputForm;

