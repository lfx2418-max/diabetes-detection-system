"""
Gemini API utility for meal plan generation
"""
import os
import google.generativeai as genai

def generate_meal_plan(patient_data, risk_level):
    """
    Generate personalized meal plan using Gemini Text API
    
    Args:
        patient_data: dict with patient information (age, bmi, glucose levels, pregnant status)
        risk_level: str - "Low", "Medium", or "High"
    
    Returns:
        str: Formatted meal plan
    """
    try:
        # Configure Gemini API
        api_key = os.getenv('GEMINI_API_KEY')
        if not api_key:
            raise ValueError("GEMINI_API_KEY not found in environment variables")
        
        genai.configure(api_key=api_key)

        # Use Gemini 1.5 Flash model for text generation (Google AI Studio)
        # Note: Remove 'models/' prefix for Google AI Studio API keys
        model = genai.GenerativeModel('gemini-1.5-flash')
        
        # Extract patient info
        age = patient_data.get('age', 'N/A')
        bmi = patient_data.get('bmi', 'N/A')
        glucose_fasting = patient_data.get('glucose_fasting', 'N/A')
        is_pregnant = patient_data.get('pregnant', False)
        
        # Create detailed prompt
        pregnancy_note = "The patient is currently pregnant. " if is_pregnant else ""
        
        prompt = f"""
        Create a personalized 7-day meal plan for a diabetes patient with the following profile:
        
        Patient Information:
        - Age: {age} years
        - BMI: {bmi}
        - Fasting Glucose: {glucose_fasting} mg/dL
        - Risk Level: {risk_level}
        - Pregnancy Status: {"Pregnant (Gestational Diabetes)" if is_pregnant else "Not Pregnant"}
        
        {pregnancy_note}Please ensure the meal plan is safe and appropriate.
        
        Requirements:
        1. Provide a complete 7-day meal plan (Day 1 to Day 7)
        2. For each day, include: Breakfast, Lunch, Dinner, and 2 Snacks
        3. Focus on low glycemic index foods
        4. Include portion sizes
        5. Ensure balanced nutrition (protein, healthy fats, complex carbs, fiber)
        6. Avoid high sugar and refined carbohydrates
        7. Include specific foods, not just categories
        8. Add brief nutritional notes for each day
        
        Format the response clearly with:
        - Day headers (DAY 1, DAY 2, etc.)
        - Meal categories (Breakfast, Lunch, Dinner, Snacks)
        - Specific food items with portions
        - Brief nutritional tip for each day
        
        Make it practical, easy to follow, and culturally diverse.
        """
        
        # Generate meal plan
        response = model.generate_content(prompt)
        meal_plan = response.text
        
        return meal_plan
        
    except Exception as e:
        print(f"Error generating meal plan: {str(e)}")
        return f"Error generating meal plan: {str(e)}\n\nPlease try again or consult with a nutritionist."

def generate_health_advice(patient_data, prediction):
    """
    Generate personalized health advice based on prediction
    
    Args:
        patient_data: dict with patient information
        prediction: dict with prediction results
    
    Returns:
        str: Health advice
    """
    try:
        api_key = os.getenv('GEMINI_API_KEY')
        if not api_key:
            raise ValueError("GEMINI_API_KEY not found in environment variables")
        
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel('gemini-1.5-flash')
        
        risk_level = prediction.get('risk_label', 'Unknown')
        risk_score = prediction.get('risk_score', 0)
        is_pregnant = patient_data.get('pregnant', False)
        
        prompt = f"""
        Provide brief, actionable health advice (3-5 bullet points) for a diabetes patient with:
        - Risk Level: {risk_level}
        - Risk Score: {risk_score}/100
        - Pregnancy Status: {"Pregnant" if is_pregnant else "Not Pregnant"}
        
        Keep it concise, practical, and encouraging.
        """
        
        response = model.generate_content(prompt)
        return response.text
        
    except Exception as e:
        print(f"Error generating health advice: {str(e)}")
        return "Please consult with your healthcare provider for personalized advice."

