"""
Risk calculation and explanation logic
"""

def calculate_risk_score(patient_data, ml_prediction):
    """
    Calculate risk score (0-100) based on patient data and ML prediction
    
    Args:
        patient_data: dict with patient information
        ml_prediction: int (0 or 1) from ML model
    
    Returns:
        int: Risk score from 0-100
    """
    
    # Base score from ML prediction
    base_score = 70 if ml_prediction == 1 else 30
    
    # Extract patient data
    glucose_fasting = float(patient_data.get('glucose_fasting', 100))
    glucose_1hr = float(patient_data.get('glucose_1hr', 140))
    glucose_2hr = float(patient_data.get('glucose_2hr', 120))
    bmi = float(patient_data.get('bmi', 25))
    blood_pressure = float(patient_data.get('blood_pressure', 120))
    age = int(patient_data.get('age', 30))
    pregnancies = int(patient_data.get('pregnancies', 0))
    
    # Adjust score based on glucose levels
    if glucose_fasting > 126:
        base_score += 15
    elif glucose_fasting > 100:
        base_score += 8
    
    if glucose_2hr > 200:
        base_score += 15
    elif glucose_2hr > 140:
        base_score += 8
    
    # Adjust for BMI
    if bmi > 30:
        base_score += 10
    elif bmi > 25:
        base_score += 5
    
    # Adjust for blood pressure
    if blood_pressure > 140:
        base_score += 8
    elif blood_pressure > 130:
        base_score += 4
    
    # Adjust for age
    if age > 45:
        base_score += 8
    elif age > 35:
        base_score += 4
    
    # Adjust for pregnancies
    if pregnancies > 3:
        base_score += 5
    
    # Ensure score is within 0-100
    risk_score = max(0, min(100, int(base_score)))
    
    return risk_score

def get_risk_label(risk_score):
    """
    Get risk label based on score
    
    Args:
        risk_score: int (0-100)
    
    Returns:
        str: "Low", "Medium", or "High"
    """
    if risk_score < 33:
        return "Low"
    elif risk_score < 66:
        return "Medium"
    else:
        return "High"

def generate_simple_explanation(patient_data, risk_score, risk_label):
    """
    Generate simple explanation of the risk assessment
    
    Args:
        patient_data: dict with patient information
        risk_score: int (0-100)
        risk_label: str ("Low", "Medium", "High")
    
    Returns:
        str: Simple explanation
    """
    
    glucose_fasting = float(patient_data.get('glucose_fasting', 100))
    glucose_2hr = float(patient_data.get('glucose_2hr', 120))
    bmi = float(patient_data.get('bmi', 25))
    
    explanations = []
    
    if risk_label == "Low":
        explanations.append("Your glucose levels are within normal range.")
        if bmi < 25:
            explanations.append("Your BMI is healthy.")
        explanations.append("Continue maintaining a healthy lifestyle.")
    
    elif risk_label == "Medium":
        if glucose_fasting > 100 or glucose_2hr > 140:
            explanations.append("Your glucose levels are slightly elevated.")
        if bmi > 25:
            explanations.append("Your BMI indicates you may be overweight.")
        explanations.append("Consider lifestyle modifications and regular monitoring.")
    
    else:  # High risk
        if glucose_fasting > 126:
            explanations.append("Your fasting glucose is significantly elevated.")
        if glucose_2hr > 200:
            explanations.append("Your 2-hour glucose is in the diabetic range.")
        if bmi > 30:
            explanations.append("Your BMI indicates obesity, which increases diabetes risk.")
        explanations.append("Consult with a healthcare provider immediately.")
    
    return " ".join(explanations)

