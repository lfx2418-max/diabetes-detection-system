# AI Diabetes Detection Backend

FastAPI backend with ML models, OCR, and AI meal planning.

## 🚀 Quick Start

### 1. Install Dependencies

```bash
cd backend
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Mac/Linux
pip install -r requirements.txt
```

### 2. Get Gemini API Key

1. Visit https://makersuite.google.com/app/apikey
2. Create a new API key
3. Copy `.env.example` to `.env`
4. Add your API key to `.env`:

```
GEMINI_API_KEY=your_actual_api_key_here
```

### 3. Train ML Models

```bash
jupyter notebook model_training.ipynb
```

Run all cells to:
- Download PIMA Diabetes Dataset
- Train 4 ML models (Random Forest, Logistic Regression, KNN, SVM)
- Save models to `model.pkl`

### 4. Run Backend Server

```bash
uvicorn app:app --reload --port 8000
```

Backend will be available at: **http://localhost:8000**

## 📡 API Endpoints

### 1. POST /ocr
Extract lab report data from image/PDF using Gemini Vision API

**Request:** Multipart form with file upload

**Response:**
```json
{
  "success": true,
  "data": {
    "glucose_fasting": 110,
    "glucose_1hr": 160,
    "glucose_2hr": 130,
    "bmi": 28.5,
    "blood_pressure": 85,
    "pregnancies": 2,
    "age": 35
  }
}
```

### 2. POST /predict
Get diabetes risk prediction from multiple ML models

**Request:**
```json
{
  "age": 35,
  "bmi": 28.5,
  "glucose_fasting": 110,
  "glucose_1hr": 160,
  "glucose_2hr": 130,
  "blood_pressure": 85,
  "pregnancies": 2,
  "pregnant": true
}
```

**Response:**
```json
{
  "risk_score": 65,
  "risk_label": "Medium",
  "simple_explanation": "Your glucose levels are slightly elevated...",
  "model_votes": {
    "random_forest": "Medium",
    "logistic_regression": "High",
    "knn": "Medium",
    "svm": "Medium"
  },
  "gestational_mode": true,
  "mother_health_score": 75,
  "baby_safety_score": 80
}
```

### 3. POST /trend
Analyze glucose trend from historical readings

**Request:**
```json
{
  "readings": [110, 115, 120, 125, 130]
}
```

**Response:**
```json
{
  "trend": "Increasing",
  "direction": "↑",
  "average": 120.0,
  "message": "Your glucose levels are trending upward...",
  "recommendations": [...]
}
```

### 4. POST /meal-plan
Generate personalized meal plan using Gemini AI

**Request:**
```json
{
  "age": 35,
  "bmi": 28.5,
  "glucose_fasting": 110,
  "pregnant": true,
  "risk_level": "Medium"
}
```

**Response:**
```json
{
  "success": true,
  "meal_plan": "DAY 1:\nBreakfast: ...",
  "risk_level": "Medium"
}
```

### 5. POST /pdf
Generate comprehensive PDF report

**Request:** Same as /predict

**Response:** PDF file download

### 6. GET /metrics
Get model performance metrics for Doctor Mode

**Response:**
```json
{
  "overall_accuracy": 0.875,
  "precision": 0.852,
  "recall": 0.891,
  "f1_score": 0.871,
  "model_accuracies": {
    "random_forest": 0.88,
    "logistic_regression": 0.85,
    "knn": 0.82,
    "svm": 0.87
  },
  "confusion_matrix": [[85, 15], [10, 44]]
}
```

## 📁 Project Structure

```
backend/
├── app.py                 # FastAPI application
├── model_training.ipynb   # ML model training notebook
├── model.pkl             # Trained models (generated)
├── requirements.txt      # Python dependencies
├── .env                  # Environment variables (create this)
├── .env.example          # Example env file
├── utils/
│   ├── ocr.py           # Gemini Vision OCR
│   ├── gemini_api.py    # Meal plan generation
│   ├── pregnancy.py     # Gestational diabetes logic
│   ├── risk_logic.py    # Risk calculation
│   ├── trend.py         # Trend analysis
│   └── pdf_gen.py       # PDF report generation
└── README.md            # This file
```

## 🧪 Testing

Test individual endpoints using curl or Postman:

```bash
# Health check
curl http://localhost:8000/health

# Get metrics
curl http://localhost:8000/metrics

# Predict (example)
curl -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -d '{"age":35,"bmi":28.5,"glucose_fasting":110,"glucose_1hr":160,"glucose_2hr":130,"blood_pressure":85,"pregnancies":2,"pregnant":false}'
```

## 🔧 Troubleshooting

**Models not loading?**
- Run `model_training.ipynb` to generate `model.pkl`

**Gemini API errors?**
- Check `.env` file has valid `GEMINI_API_KEY`
- Verify API key at https://makersuite.google.com/app/apikey

**CORS errors?**
- Frontend URL is whitelisted in `app.py` (line 32)
- Default: http://localhost:5173

## 📝 Notes

- Backend runs on port 8000
- Frontend should run on port 5173
- All 6 endpoints are fully functional
- Supports both regular and gestational diabetes assessment

