"""
PDF report generation using reportlab
"""
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from io import BytesIO
from datetime import datetime

def generate_pdf_report(patient_data, prediction, meal_plan=None):
    """
    Generate comprehensive PDF report
    
    Args:
        patient_data: dict with patient information
        prediction: dict with prediction results
        meal_plan: str with meal plan (optional)
    
    Returns:
        BytesIO: PDF file as bytes
    """
    
    # Create PDF in memory
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=letter,
                           rightMargin=72, leftMargin=72,
                           topMargin=72, bottomMargin=18)
    
    # Container for PDF elements
    elements = []
    
    # Styles
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor=colors.HexColor('#667eea'),
        spaceAfter=30,
        alignment=TA_CENTER
    )
    
    heading_style = ParagraphStyle(
        'CustomHeading',
        parent=styles['Heading2'],
        fontSize=16,
        textColor=colors.HexColor('#667eea'),
        spaceAfter=12,
        spaceBefore=12
    )
    
    # Title
    title = Paragraph("AI Diabetes Detection Report", title_style)
    elements.append(title)
    
    # Date
    date_text = f"Generated on: {datetime.now().strftime('%B %d, %Y at %I:%M %p')}"
    elements.append(Paragraph(date_text, styles['Normal']))
    elements.append(Spacer(1, 20))
    
    # Patient Information Section
    elements.append(Paragraph("Patient Information", heading_style))
    
    patient_info_data = [
        ['Age', f"{patient_data.get('age', 'N/A')} years"],
        ['BMI', f"{patient_data.get('bmi', 'N/A')}"],
        ['Fasting Glucose', f"{patient_data.get('glucose_fasting', 'N/A')} mg/dL"],
        ['1-Hour Glucose', f"{patient_data.get('glucose_1hr', 'N/A')} mg/dL"],
        ['2-Hour Glucose', f"{patient_data.get('glucose_2hr', 'N/A')} mg/dL"],
        ['Blood Pressure', f"{patient_data.get('blood_pressure', 'N/A')} mmHg"],
        ['Pregnancies', f"{patient_data.get('pregnancies', 'N/A')}"],
        ['Pregnant', 'Yes' if patient_data.get('pregnant') else 'No'],
    ]
    
    patient_table = Table(patient_info_data, colWidths=[2.5*inch, 3*inch])
    patient_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#f3f4f6')),
        ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
        ('TOPPADDING', (0, 0), (-1, -1), 8),
        ('GRID', (0, 0), (-1, -1), 1, colors.grey)
    ]))
    
    elements.append(patient_table)
    elements.append(Spacer(1, 20))
    
    # Risk Assessment Section
    elements.append(Paragraph("Risk Assessment", heading_style))
    
    risk_score = prediction.get('risk_score', 0)
    risk_label = prediction.get('risk_label', 'Unknown')
    
    # Color code based on risk
    if risk_label == 'Low':
        risk_color = colors.HexColor('#10b981')
    elif risk_label == 'Medium':
        risk_color = colors.HexColor('#f59e0b')
    else:
        risk_color = colors.HexColor('#ef4444')
    
    risk_data = [
        ['Risk Score', f"{risk_score}/100"],
        ['Risk Level', risk_label],
        ['Explanation', prediction.get('simple_explanation', 'N/A')],
    ]
    
    risk_table = Table(risk_data, colWidths=[2.5*inch, 3*inch])
    risk_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#f3f4f6')),
        ('BACKGROUND', (1, 1), (1, 1), risk_color),
        ('TEXTCOLOR', (1, 1), (1, 1), colors.white),
        ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
        ('FONTNAME', (1, 1), (1, 1), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
        ('TOPPADDING', (0, 0), (-1, -1), 8),
        ('GRID', (0, 0), (-1, -1), 1, colors.grey),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
    ]))
    
    elements.append(risk_table)
    elements.append(Spacer(1, 20))

    # Model Predictions Section
    if 'model_votes' in prediction:
        elements.append(Paragraph("Multi-Model Analysis", heading_style))

        model_votes = prediction['model_votes']
        model_data = [['Model', 'Prediction']]
        model_data.append(['Random Forest', model_votes.get('random_forest', 'N/A')])
        model_data.append(['Logistic Regression', model_votes.get('logistic_regression', 'N/A')])
        model_data.append(['K-Nearest Neighbors', model_votes.get('knn', 'N/A')])
        model_data.append(['Support Vector Machine', model_votes.get('svm', 'N/A')])

        model_table = Table(model_data, colWidths=[3*inch, 2.5*inch])
        model_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#667eea')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, -1), 10),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
            ('TOPPADDING', (0, 0), (-1, -1), 8),
            ('GRID', (0, 0), (-1, -1), 1, colors.grey),
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f9fafb')])
        ]))

        elements.append(model_table)
        elements.append(Spacer(1, 20))

    # Gestational Diabetes Section (if pregnant)
    if prediction.get('gestational_mode'):
        elements.append(Paragraph("Gestational Diabetes Assessment", heading_style))

        gestational_data = [
            ['Mother Health Score', f"{prediction.get('mother_health_score', 'N/A')}/100"],
            ['Baby Safety Score', f"{prediction.get('baby_safety_score', 'N/A')}/100"],
        ]

        gest_table = Table(gestational_data, colWidths=[2.5*inch, 3*inch])
        gest_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#fef3c7')),
            ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, -1), 10),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
            ('TOPPADDING', (0, 0), (-1, -1), 8),
            ('GRID', (0, 0), (-1, -1), 1, colors.grey)
        ]))

        elements.append(gest_table)
        elements.append(Spacer(1, 20))

    # Meal Plan Section
    if meal_plan:
        elements.append(PageBreak())
        elements.append(Paragraph("Personalized Meal Plan", heading_style))

        # Split meal plan into paragraphs
        meal_plan_lines = meal_plan.split('\n')
        for line in meal_plan_lines:
            if line.strip():
                if line.strip().startswith('DAY') or line.strip().startswith('Day'):
                    # Day headers in bold
                    elements.append(Paragraph(f"<b>{line}</b>", styles['Normal']))
                else:
                    elements.append(Paragraph(line, styles['Normal']))

        elements.append(Spacer(1, 20))

    # Recommendations Section
    elements.append(PageBreak())
    elements.append(Paragraph("Recommendations", heading_style))

    recommendations = [
        "• Monitor your blood glucose levels regularly",
        "• Follow the personalized meal plan provided",
        "• Engage in at least 30 minutes of moderate exercise daily",
        "• Stay hydrated - drink 8-10 glasses of water per day",
        "• Get adequate sleep (7-9 hours per night)",
        "• Manage stress through relaxation techniques",
        "• Attend regular check-ups with your healthcare provider",
    ]

    if patient_data.get('pregnant'):
        recommendations.append("• Attend all prenatal appointments")
        recommendations.append("• Monitor fetal movements daily")

    for rec in recommendations:
        elements.append(Paragraph(rec, styles['Normal']))

    elements.append(Spacer(1, 20))

    # Disclaimer
    disclaimer_style = ParagraphStyle(
        'Disclaimer',
        parent=styles['Normal'],
        fontSize=8,
        textColor=colors.grey,
        alignment=TA_CENTER
    )

    disclaimer = """
    <b>Disclaimer:</b> This report is generated by an AI system and is for informational purposes only.
    It should not replace professional medical advice, diagnosis, or treatment.
    Always consult with a qualified healthcare provider regarding any medical concerns.
    """

    elements.append(Spacer(1, 30))
    elements.append(Paragraph(disclaimer, disclaimer_style))

    # Build PDF
    doc.build(elements)

    # Get PDF bytes
    buffer.seek(0)
    return buffer

