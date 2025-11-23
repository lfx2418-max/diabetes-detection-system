"""
Trend analysis for glucose readings
"""
import numpy as np

def analyze_glucose_trend(readings):
    """
    Analyze trend in glucose readings
    
    Args:
        readings: list of glucose values (numbers)
    
    Returns:
        dict: Trend analysis results
    """
    
    if not readings or len(readings) < 2:
        return {
            "trend": "Insufficient Data",
            "direction": "N/A",
            "average": 0,
            "message": "Need at least 2 readings to analyze trend"
        }
    
    # Convert to numpy array
    values = np.array(readings, dtype=float)
    
    # Calculate basic statistics
    average = float(np.mean(values))
    std_dev = float(np.std(values))
    min_val = float(np.min(values))
    max_val = float(np.max(values))
    
    # Calculate trend using linear regression
    x = np.arange(len(values))
    
    # Fit a line: y = mx + b
    if len(values) >= 2:
        coefficients = np.polyfit(x, values, 1)
        slope = coefficients[0]
    else:
        slope = 0
    
    # Determine trend direction
    # Threshold for considering trend significant
    threshold = 2.0  # mg/dL per reading
    
    if slope > threshold:
        trend = "Increasing"
        direction = "↑"
        message = "Your glucose levels are trending upward. Consider reviewing your diet and activity."
    elif slope < -threshold:
        trend = "Decreasing"
        direction = "↓"
        message = "Your glucose levels are trending downward. Good progress!"
    else:
        trend = "Stable"
        direction = "→"
        message = "Your glucose levels are relatively stable."
    
    # Check if values are in healthy range
    healthy_min = 70
    healthy_max = 140
    
    in_range_count = sum(1 for v in values if healthy_min <= v <= healthy_max)
    in_range_percentage = (in_range_count / len(values)) * 100
    
    # Additional insights
    if average > 180:
        health_status = "High - Consult your doctor"
    elif average > 140:
        health_status = "Elevated - Monitor closely"
    elif average < 70:
        health_status = "Low - Risk of hypoglycemia"
    else:
        health_status = "Normal range"
    
    return {
        "trend": trend,
        "direction": direction,
        "slope": float(slope),
        "average": round(average, 1),
        "std_dev": round(std_dev, 1),
        "min": round(min_val, 1),
        "max": round(max_val, 1),
        "in_range_percentage": round(in_range_percentage, 1),
        "health_status": health_status,
        "message": message,
        "reading_count": len(values)
    }

def get_trend_recommendations(trend_result):
    """
    Get recommendations based on trend analysis
    
    Args:
        trend_result: dict from analyze_glucose_trend
    
    Returns:
        list: Recommendations
    """
    recommendations = []
    
    trend = trend_result.get("trend", "Stable")
    average = trend_result.get("average", 100)
    in_range_pct = trend_result.get("in_range_percentage", 100)
    
    if trend == "Increasing":
        recommendations.append("Review your recent meals and identify high-carb foods")
        recommendations.append("Increase physical activity")
        recommendations.append("Check medication adherence if prescribed")
    
    elif trend == "Decreasing":
        recommendations.append("Continue your current healthy habits")
        recommendations.append("Monitor for signs of hypoglycemia if levels drop too low")
    
    if average > 140:
        recommendations.append("Aim for more consistent glucose control")
        recommendations.append("Consider consulting with a dietitian")
    
    if in_range_pct < 70:
        recommendations.append(f"Only {in_range_pct:.0f}% of readings are in healthy range")
        recommendations.append("Focus on achieving more consistent glucose levels")
    
    if not recommendations:
        recommendations.append("Keep up the good work!")
        recommendations.append("Continue regular monitoring")
    
    return recommendations

