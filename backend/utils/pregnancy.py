"""
Gestational diabetes assessment logic
"""

def assess_gestational_diabetes(patient_data):
    """
    Assess gestational diabetes risk and calculate mother/baby safety scores
    
    Gestational Diabetes Thresholds (mg/dL):
    - Fasting: < 95
    - 1-hour: < 140
    - 2-hour: < 120
    
    Args:
        patient_data: dict with glucose levels and other patient info
    
    Returns:
        dict: Assessment results with mother_health_score and baby_safety_score
    """
    
    glucose_fasting = float(patient_data.get('glucose_fasting', 0))
    glucose_1hr = float(patient_data.get('glucose_1hr', 0))
    glucose_2hr = float(patient_data.get('glucose_2hr', 0))
    bmi = float(patient_data.get('bmi', 25))
    age = int(patient_data.get('age', 30))
    
    # Gestational diabetes thresholds
    FASTING_THRESHOLD = 95
    ONE_HR_THRESHOLD = 140
    TWO_HR_THRESHOLD = 120
    
    # Calculate deviations from thresholds
    fasting_deviation = max(0, glucose_fasting - FASTING_THRESHOLD)
    one_hr_deviation = max(0, glucose_1hr - ONE_HR_THRESHOLD)
    two_hr_deviation = max(0, glucose_2hr - TWO_HR_THRESHOLD)
    
    # Check if values exceed thresholds
    fasting_exceeds = glucose_fasting > FASTING_THRESHOLD
    one_hr_exceeds = glucose_1hr > ONE_HR_THRESHOLD
    two_hr_exceeds = glucose_2hr > TWO_HR_THRESHOLD
    
    # Count how many thresholds are exceeded
    thresholds_exceeded = sum([fasting_exceeds, one_hr_exceeds, two_hr_exceeds])
    
    # Calculate Mother Health Score (0-100, higher is better)
    mother_base_score = 100
    
    # Deduct points for threshold violations
    if fasting_exceeds:
        mother_base_score -= min(20, fasting_deviation * 0.5)
    if one_hr_exceeds:
        mother_base_score -= min(20, one_hr_deviation * 0.3)
    if two_hr_exceeds:
        mother_base_score -= min(20, two_hr_deviation * 0.4)
    
    # Additional risk factors
    if bmi > 30:
        mother_base_score -= 10
    elif bmi > 25:
        mother_base_score -= 5
    
    if age > 35:
        mother_base_score -= 5
    
    mother_health_score = max(0, min(100, int(mother_base_score)))
    
    # Calculate Baby Safety Score (0-100, higher is better)
    baby_base_score = 100
    
    # Baby is more sensitive to glucose levels
    if fasting_exceeds:
        baby_base_score -= min(25, fasting_deviation * 0.6)
    if one_hr_exceeds:
        baby_base_score -= min(25, one_hr_deviation * 0.4)
    if two_hr_exceeds:
        baby_base_score -= min(25, two_hr_deviation * 0.5)
    
    # Multiple threshold violations are more concerning for baby
    if thresholds_exceeded >= 2:
        baby_base_score -= 10
    if thresholds_exceeded == 3:
        baby_base_score -= 15
    
    baby_safety_score = max(0, min(100, int(baby_base_score)))
    
    # Determine risk level
    if thresholds_exceeded == 0:
        gestational_risk = "Low"
        recommendation = "Glucose levels are within normal range for pregnancy. Continue monitoring."
    elif thresholds_exceeded == 1:
        gestational_risk = "Moderate"
        recommendation = "One glucose threshold exceeded. Consult your OB-GYN for dietary guidance."
    else:
        gestational_risk = "High"
        recommendation = "Multiple thresholds exceeded. Immediate consultation with OB-GYN recommended."
    
    return {
        "mother_health_score": mother_health_score,
        "baby_safety_score": baby_safety_score,
        "gestational_risk": gestational_risk,
        "thresholds_exceeded": thresholds_exceeded,
        "recommendation": recommendation,
        "threshold_status": {
            "fasting": "Normal" if not fasting_exceeds else "Elevated",
            "one_hour": "Normal" if not one_hr_exceeds else "Elevated",
            "two_hour": "Normal" if not two_hr_exceeds else "Elevated"
        }
    }

def get_pregnancy_safe_ranges():
    """
    Get pregnancy-safe glucose ranges
    
    Returns:
        dict: Safe ranges for pregnant women
    """
    return {
        "glucose_fasting": {"min": 70, "max": 95, "unit": "mg/dL"},
        "glucose_1hr": {"min": 70, "max": 140, "unit": "mg/dL"},
        "glucose_2hr": {"min": 70, "max": 120, "unit": "mg/dL"},
        "blood_pressure": {"min": 90, "max": 120, "unit": "mmHg (systolic)"},
        "bmi": {"min": 18.5, "max": 25, "unit": "kg/m²"}
    }

