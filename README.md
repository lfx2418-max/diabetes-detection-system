# 🏥 AI Diabetes Detection & Meal Planner System

A comprehensive full-stack application for diabetes risk assessment using machine learning, OCR for lab report extraction, and AI-powered meal planning.

## 🎯 Features

### Core Functionality
- **OCR Lab Report Extraction**: Upload lab reports (JPG/PNG/PDF) and automatically extract glucose levels, BMI, blood pressure using Gemini Vision API
- **Manual Input Form**: Enter patient data manually with comprehensive validation
- **Multi-Model ML Prediction**: Uses 4 ML models (Random Forest, Logistic Regression, KNN, SVM) with majority voting
- **Gestational Diabetes Mode**: Special assessment for pregnant patients with mother & baby health scores
- **AI Meal Plan Generation**: Personalized 7-day meal plans using Gemini Text API
- **Trend Analysis**: Track historical glucose readings with trend detection
- **Wearable Glucose Simulation**: Real-time glucose monitoring simulation
- **PDF Report Generation**: Download comprehensive health reports
- **Doctor Mode**: View model performance metrics and analytics

### Technology Stack
- **Frontend**: React + Vite, Chart.js, React Router, Axios
- **Backend**: Python FastAPI
- **ML Models**: scikit-learn (Random Forest, Logistic Regression, KNN, SVM)
- **AI APIs**: Google Gemini Vision & Text APIs
- **PDF Generation**: ReportLab
- **Dataset**: PIMA Diabetes Dataset

## 📁 Project Structure

```
Capstone project/
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── InputForm.jsx
│   │   │   ├── OcrUploader.jsx
│   │   │   ├── Gauge.jsx
│   │   │   ├── BarChart.jsx
│   │   │   ├── TrendChart.jsx
│   │   │   ├── ModelComparison.jsx
│   │   │   └── GlucoseStream.jsx
│   │   ├── pages/
│   │   │   ├── Home.jsx
│   │   │   └── DoctorMode.jsx
│   │   ├── services/
│   │   │   └── api.js
│   │   ├── App.jsx
│   │   ├── App.css
│   │   └── main.jsx
│   └── package.json
├── backend/
│   ├── app.py
│   ├── model.pkl
│   ├── model_training.ipynb
│   ├── utils/
│   │   ├── ocr.py
│   │   ├── gemini_api.py
│   │   ├── pregnancy.py
│   │   ├── risk_logic.py
│   │   ├── trend.py
│   │   └── pdf_gen.py
│   └── requirements.txt
└── README.md
```

## 🚀 Setup Instructions

### Prerequisites
- Node.js (v18 or higher)
- Python 3.8+
- Google Gemini API Key ([Get it here](https://makersuite.google.com/app/apikey))

### Backend Setup

1. **Navigate to backend directory**:
```bash
cd backend
```

2. **Create virtual environment**:
```bash
python -m venv venv
```

3. **Activate virtual environment**:
- Windows: `venv\Scripts\activate`
- Mac/Linux: `source venv/bin/activate`

4. **Install dependencies**:
```bash
pip install -r requirements.txt
```

5. **Create `.env` file** in backend directory:
```env
GEMINI_API_KEY=your_gemini_api_key_here
```

6. **Train the ML models**:

**Option A - Using Python script (Recommended)**:
```bash
python train_models.py
```

**Option B - Using Jupyter notebook**:
```bash
jupyter notebook model_training.ipynb
```
Run all cells to train models and generate `model.pkl`

7. **Start the backend server**:
```bash
uvicorn app:app --reload --port 8000
```

Backend will run at: `http://localhost:8000`

### Frontend Setup

1. **Navigate to frontend directory**:
```bash
cd frontend
```

2. **Install dependencies** (already done during setup):
```bash
npm install
```

3. **Start the development server**:
```bash
npm run dev
```

Frontend will run at: `http://localhost:5173`

## 🎮 Usage

1. **Open your browser** and navigate to `http://localhost:5173`

2. **Choose input method**:
   - **Upload Lab Report**: Click "Upload Lab Report" tab and upload a JPG/PNG/PDF
   - **Manual Input**: Fill in the form with patient data

3. **Toggle Pregnancy Mode** if applicable (enables gestational diabetes assessment)

4. **Click "Analyze Risk"** to get predictions from 4 ML models

5. **View Results**:
   - Risk score gauge (0-100)
   - Comparison chart vs normal ranges
   - Multi-model predictions
   - Gestational scores (if pregnant)

6. **Generate Meal Plan**: Click "Generate Meal Plan" for AI-powered nutrition advice

7. **Download PDF Report**: Get a comprehensive PDF report

8. **Track Trends**: Add historical glucose readings to see trend analysis

9. **Simulate Wearable**: Click "Start Glucose Stream" for real-time monitoring simulation

10. **Doctor Mode**: Navigate to Doctor Mode to view model performance metrics

## 📊 API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/ocr` | POST | Extract data from lab report image/PDF |
| `/predict` | POST | Get diabetes risk prediction |
| `/trend` | POST | Analyze glucose trend |
| `/meal-plan` | POST | Generate personalized meal plan |
| `/pdf` | POST | Generate PDF report |
| `/metrics` | GET | Get model performance metrics |

## 🔬 ML Models

The system uses 4 machine learning models trained on the PIMA Diabetes Dataset:

1. **Random Forest**: Ensemble method with high accuracy (75.3%)
2. **Logistic Regression**: Statistical probability model (71.4%)
3. **K-Nearest Neighbors**: Pattern matching algorithm (70.1%)
4. **Support Vector Machine**: Advanced classification (75.3%)

**Performance Metrics:**
- Overall Accuracy: 73.1%
- Precision: 62.8%
- Recall: 56.5%
- F1 Score: 59.5%
- Training Samples: 614
- Testing Samples: 154

**Majority voting** is used to determine the final risk assessment.

## 🤰 Gestational Diabetes Thresholds

For pregnant patients, the system uses medical thresholds:
- Fasting Glucose: < 95 mg/dL
- 1-Hour Post-Meal: < 140 mg/dL
- 2-Hour Post-Meal: < 120 mg/dL

## 📝 License

This project is for educational purposes.

## 👨‍💻 Author

Capstone Project - AI Diabetes Detection System

