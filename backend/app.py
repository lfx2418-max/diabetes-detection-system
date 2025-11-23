"""
FastAPI Backend for AI Diabetes Detection & Meal Planner System
"""
from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from typing import Optional, List
import joblib
import numpy as np
import os
from dotenv import load_dotenv

# Import utility functions
from utils.ocr import extract_lab_data
from utils.gemini_api import generate_meal_plan, generate_health_advice
from utils.pregnancy import assess_gestational_diabetes, get_pregnancy_safe_ranges
from utils.risk_logic import calculate_risk_score, get_risk_label, generate_simple_explanation
from utils.trend import analyze_glucose_trend, get_trend_recommendations
from utils.pdf_gen import generate_pdf_report

# Load environment variables
load_dotenv()

# Initialize FastAPI app
app = FastAPI(
    title="AI Diabetes Detection API",
    description="ML-powered diabetes risk assessment with personalized meal planning",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://localhost:3000",
        "https://*.vercel.app",
        "https://*.netlify.app",
        "*"  # Allow all origins (you can restrict this later)
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load ML models on startup
model_data = None

@app.on_event("startup")
async def load_models():
    global model_data
    try:
        model_data = joblib.load('model.pkl')
        print("✅ ML models loaded successfully!")
        print(f"Available models: {[k for k in model_data.keys() if k not in ['scaler', 'metrics', 'feature_names']]}")
    except FileNotFoundError:
        print("⚠️  model.pkl not found. Please run model_training.ipynb first!")
        model_data = None

# Pydantic models for request/response
class PatientData(BaseModel):
    age: float
    bmi: float
    glucose_fasting: float
    glucose_1hr: float
    glucose_2hr: float
    blood_pressure: float
    pregnancies: int
    pregnant: bool = False

class PredictionResponse(BaseModel):
    risk_score: int
    risk_label: str
    simple_explanation: str
    model_votes: dict
    gestational_mode: bool
    mother_health_score: Optional[int] = None
    baby_safety_score: Optional[int] = None

class TrendRequest(BaseModel):
    readings: List[float]

class MealPlanRequest(BaseModel):
    age: float
    bmi: float
    glucose_fasting: float
    pregnant: bool
    risk_level: str

# Root endpoint
@app.get("/")
async def root():
    return {
        "message": "AI Diabetes Detection API",
        "status": "running",
        "models_loaded": model_data is not None
    }

# Endpoint 1: OCR - Extract lab report data
@app.post("/ocr")
async def ocr_endpoint(file: UploadFile = File(...)):
    """
    Extract diabetes-related values from lab report image/PDF using Gemini Vision API
    """
    try:
        # Read file content
        file_content = await file.read()
        file_type = file.content_type
        
        # Extract data using Gemini Vision
        extracted_data = extract_lab_data(file_content, file_type)
        
        return {
            "success": True,
            "data": extracted_data,
            "filename": file.filename
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"OCR extraction failed: {str(e)}")

# Endpoint 2: Predict - Get diabetes risk prediction
@app.post("/predict", response_model=PredictionResponse)
async def predict_endpoint(patient_data: PatientData):
    """
    Predict diabetes risk using multiple ML models with majority voting
    """
    try:
        if model_data is None:
            raise HTTPException(status_code=503, detail="ML models not loaded. Run model_training.ipynb first.")
        
        # Prepare input features (matching PIMA dataset order)
        # PIMA features: Pregnancies, Glucose, BloodPressure, SkinThickness, Insulin, BMI, DiabetesPedigreeFunction, Age
        # We'll use available data and set defaults for missing features
        features = np.array([[
            patient_data.pregnancies,
            patient_data.glucose_fasting,  # Using fasting glucose as main glucose
            patient_data.blood_pressure,
            0,  # SkinThickness - not available, use default
            0,  # Insulin - not available, use default
            patient_data.bmi,
            0.5,  # DiabetesPedigreeFunction - not available, use default
            patient_data.age
        ]])
        
        # Scale features
        scaler = model_data['scaler']
        features_scaled = scaler.transform(features)

        # Get predictions from all 4 models
        rf_pred = int(model_data['random_forest'].predict(features_scaled)[0])
        lr_pred = int(model_data['logistic_regression'].predict(features_scaled)[0])
        knn_pred = int(model_data['knn'].predict(features_scaled)[0])
        svm_pred = int(model_data['svm'].predict(features_scaled)[0])

        # Convert predictions to risk labels
        def pred_to_label(pred):
            return "High" if pred == 1 else "Low"

        model_votes = {
            "random_forest": pred_to_label(rf_pred),
            "logistic_regression": pred_to_label(lr_pred),
            "knn": pred_to_label(knn_pred),
            "svm": pred_to_label(svm_pred)
        }

        # Majority voting
        predictions = [rf_pred, lr_pred, knn_pred, svm_pred]
        majority_prediction = 1 if sum(predictions) >= 2 else 0

        # Calculate risk score
        patient_dict = patient_data.dict()
        risk_score = calculate_risk_score(patient_dict, majority_prediction)
        risk_label = get_risk_label(risk_score)
        simple_explanation = generate_simple_explanation(patient_dict, risk_score, risk_label)

        # Prepare response
        response = {
            "risk_score": risk_score,
            "risk_label": risk_label,
            "simple_explanation": simple_explanation,
            "model_votes": model_votes,
            "gestational_mode": patient_data.pregnant
        }

        # If pregnant, add gestational diabetes assessment
        if patient_data.pregnant:
            gestational_assessment = assess_gestational_diabetes(patient_dict)
            response["mother_health_score"] = gestational_assessment["mother_health_score"]
            response["baby_safety_score"] = gestational_assessment["baby_safety_score"]

        return response

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Prediction failed: {str(e)}")

# Endpoint 3: Trend Analysis
@app.post("/trend")
async def trend_endpoint(trend_request: TrendRequest):
    """
    Analyze glucose trend from historical readings
    """
    try:
        readings = trend_request.readings

        if len(readings) < 2:
            return {
                "trend": "Insufficient Data",
                "message": "Need at least 2 readings to analyze trend"
            }

        # Analyze trend
        trend_result = analyze_glucose_trend(readings)
        recommendations = get_trend_recommendations(trend_result)

        return {
            **trend_result,
            "recommendations": recommendations
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Trend analysis failed: {str(e)}")

# Endpoint 4: Generate Meal Plan
@app.post("/meal-plan")
async def meal_plan_endpoint(meal_plan_request: MealPlanRequest):
    """
    Generate personalized meal plan using Gemini AI
    """
    try:
        patient_dict = meal_plan_request.dict()
        risk_level = meal_plan_request.risk_level

        # Generate meal plan
        meal_plan = generate_meal_plan(patient_dict, risk_level)

        return {
            "success": True,
            "meal_plan": meal_plan,
            "risk_level": risk_level
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Meal plan generation failed: {str(e)}")

# Endpoint 5: Generate PDF Report
@app.post("/pdf")
async def pdf_endpoint(patient_data: PatientData):
    """
    Generate comprehensive PDF report
    """
    try:
        # First get prediction
        if model_data is None:
            raise HTTPException(status_code=503, detail="ML models not loaded")

        # Prepare features and get prediction (same as predict endpoint)
        features = np.array([[
            patient_data.pregnancies,
            patient_data.glucose_fasting,
            patient_data.blood_pressure,
            0, 0,
            patient_data.bmi,
            0.5,
            patient_data.age
        ]])

        features_scaled = model_data['scaler'].transform(features)

        # Get predictions
        rf_pred = int(model_data['random_forest'].predict(features_scaled)[0])
        lr_pred = int(model_data['logistic_regression'].predict(features_scaled)[0])
        knn_pred = int(model_data['knn'].predict(features_scaled)[0])
        svm_pred = int(model_data['svm'].predict(features_scaled)[0])

        def pred_to_label(pred):
            return "High" if pred == 1 else "Low"

        model_votes = {
            "random_forest": pred_to_label(rf_pred),
            "logistic_regression": pred_to_label(lr_pred),
            "knn": pred_to_label(knn_pred),
            "svm": pred_to_label(svm_pred)
        }

        majority_prediction = 1 if sum([rf_pred, lr_pred, knn_pred, svm_pred]) >= 2 else 0

        patient_dict = patient_data.dict()
        risk_score = calculate_risk_score(patient_dict, majority_prediction)
        risk_label = get_risk_label(risk_score)
        simple_explanation = generate_simple_explanation(patient_dict, risk_score, risk_label)

        prediction = {
            "risk_score": risk_score,
            "risk_label": risk_label,
            "simple_explanation": simple_explanation,
            "model_votes": model_votes,
            "gestational_mode": patient_data.pregnant
        }

        if patient_data.pregnant:
            gestational_assessment = assess_gestational_diabetes(patient_dict)
            prediction["mother_health_score"] = gestational_assessment["mother_health_score"]
            prediction["baby_safety_score"] = gestational_assessment["baby_safety_score"]

        # Generate PDF
        pdf_buffer = generate_pdf_report(patient_dict, prediction)

        # Return as streaming response
        return StreamingResponse(
            pdf_buffer,
            media_type="application/pdf",
            headers={"Content-Disposition": "attachment; filename=diabetes_report.pdf"}
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"PDF generation failed: {str(e)}")

# Endpoint 6: Get Model Metrics
@app.get("/metrics")
async def metrics_endpoint():
    """
    Get model performance metrics for Doctor Mode
    """
    try:
        if model_data is None:
            raise HTTPException(status_code=503, detail="ML models not loaded")

        metrics = model_data.get('metrics', {})

        return {
            "success": True,
            "overall_accuracy": metrics.get('overall_accuracy', 0),
            "precision": metrics.get('precision', 0),
            "recall": metrics.get('recall', 0),
            "f1_score": metrics.get('f1_score', 0),
            "model_accuracies": metrics.get('model_accuracies', {}),
            "confusion_matrix": metrics.get('confusion_matrix', []),
            "training_samples": metrics.get('training_samples', 0),
            "testing_samples": metrics.get('testing_samples', 0)
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to retrieve metrics: {str(e)}")

# Health check endpoint
@app.get("/health")
async def health_check():
    """
    Health check endpoint
    """
    return {
        "status": "healthy",
        "models_loaded": model_data is not None,
        "gemini_api_configured": os.getenv('GEMINI_API_KEY') is not None
    }

if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)

