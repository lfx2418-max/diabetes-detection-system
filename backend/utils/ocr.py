"""
OCR utility using Gemini Vision API to extract lab report values
"""
import os
import google.generativeai as genai
from PIL import Image
import io

def extract_lab_data(file_content, file_type):
    """
    Extract diabetes-related values from lab report image/PDF using Gemini Vision API
    
    Args:
        file_content: Binary content of the file
        file_type: Type of file (image/jpeg, image/png, application/pdf)
    
    Returns:
        dict: Extracted values or None if not found
    """
    try:
        # Configure Gemini API
        api_key = os.getenv('GEMINI_API_KEY')
        if not api_key:
            raise ValueError("GEMINI_API_KEY not found in environment variables")
        
        genai.configure(api_key=api_key)

        # Use Gemini 1.5 Flash model (supports vision - Google AI Studio)
        model = genai.GenerativeModel('gemini-1.5-flash')
        
        # Prepare the image
        if file_type.startswith('image'):
            image = Image.open(io.BytesIO(file_content))
        else:
            # For PDF, we'll use the first page
            # Note: Gemini can handle PDFs directly
            image = file_content
        
        # Create a detailed prompt for extraction
        prompt = """
        Analyze this medical lab report and extract the following diabetes-related values.
        Return ONLY a JSON object with these exact keys (use null if value not found):
        
        {
            "glucose_fasting": <number in mg/dL>,
            "glucose_1hr": <number in mg/dL>,
            "glucose_2hr": <number in mg/dL>,
            "bmi": <number>,
            "blood_pressure": <systolic number>,
            "pregnancies": <number>,
            "age": <number>
        }
        
        Look for terms like:
        - Fasting glucose, FBS, Fasting blood sugar
        - 1-hour glucose, 1hr glucose, OGTT 1hr
        - 2-hour glucose, 2hr glucose, OGTT 2hr
        - BMI, Body Mass Index
        - Blood pressure (use systolic value), BP
        - Number of pregnancies, gravida
        - Age, patient age
        
        Return ONLY the JSON object, no other text.
        """
        
        # Generate response
        if isinstance(image, bytes):
            # For PDF
            response = model.generate_content([prompt, {"mime_type": file_type, "data": file_content}])
        else:
            # For images
            response = model.generate_content([prompt, image])
        
        # Parse the response
        import json
        result_text = response.text.strip()
        
        # Remove markdown code blocks if present
        if result_text.startswith('```'):
            result_text = result_text.split('```')[1]
            if result_text.startswith('json'):
                result_text = result_text[4:]
            result_text = result_text.strip()
        
        extracted_data = json.loads(result_text)
        
        # Ensure all expected keys are present
        expected_keys = ['glucose_fasting', 'glucose_1hr', 'glucose_2hr', 'bmi', 'blood_pressure', 'pregnancies', 'age']
        for key in expected_keys:
            if key not in extracted_data:
                extracted_data[key] = None
        
        return extracted_data
        
    except Exception as e:
        print(f"Error in OCR extraction: {str(e)}")
        # Return null values if extraction fails
        return {
            "glucose_fasting": None,
            "glucose_1hr": None,
            "glucose_2hr": None,
            "bmi": None,
            "blood_pressure": None,
            "pregnancies": None,
            "age": None,
            "error": str(e)
        }

