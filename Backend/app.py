# app.py
from flask import Flask, request, jsonify
from flask_cors import CORS
import pandas as pd
import joblib
import os
from google import genai

app = Flask(__name__)
CORS(app)

# Initialize Gemini Client
# Replace 'YOUR_GEMINI_API_KEY_HERE' with your actual key from Google AI Studio
GEMINI_API_KEY = "AQ.Ab8RN6Jgfew9au7WXgIOsCwpFIoVjqP8Yw7-MxKlpjvWR5jMTg"
ai_client = genai.Client(api_key=GEMINI_API_KEY)

# 1. Get the directory where app.py lives
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, 'Saved Model', 'social_media_addiction_model.pkl')

# 2. Load the pipeline once when the server boots up
if os.path.exists(MODEL_PATH):
    pipeline = joblib.load(MODEL_PATH)
    print(f"\n🚀 Success! ML Pipeline loaded perfectly from: {MODEL_PATH}\n")
else:
    raise FileNotFoundError(f"Could not find the file at '{MODEL_PATH}'.")

def get_gemini_recommendation(score, student_profile):
    """Calls Gemini API to generate personalized advice based on the profile data."""
    try:
        prompt = f"""
        You are an empathetic student counselor and mental health expert. 
        A student has been assessed for social media addiction, scoring {score}/10 (High Risk).
        
        Student Context:
        - Age: {student_profile.get('Age')}
        - Most Used Platform: {student_profile.get('Most_Used_Platform')}
        - Daily Usage: {student_profile.get('Avg_Daily_Usage_Hours')} hours
        - Sleep: {student_profile.get('Sleep_Hours_Per_Night')} hours/night
        - Affects Academics: {student_profile.get('Affects_Academic_Performance')}
        - Mental Health Self-Score: {student_profile.get('Mental_Health_Score')}/10
        
        Provide a concise, highly practical, bulleted action plan (3-4 points max) tailored specifically to their profile. 
        Keep the tone supportive, direct, and actionable. Do not use generic introductions. Start immediately with the advice.
        """
        
        response = ai_client.models.generate_content(
            model='gemini-2.5-flash',
            contents=prompt,
        )
        return response.text
    except Exception as e:
        return f"Focus on reducing daily screen time from {student_profile.get('Avg_Daily_Usage_Hours')} hours and prioritizing sleep."

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.get_json()
        if not data:
            return jsonify({'status': 'error', 'message': 'No data provided'}), 400

        input_df = pd.DataFrame([data])
        prediction = pipeline.predict(input_df)
        final_score = round(float(prediction[0]), 2)

        # Base response structure
        response_data = {
            'status': 'success',
            'predicted_addiction_score': final_score,
            'recommendation': "Your social media usage is healthy! Keep up the great balance between screen time and real-world activities."
        }

        # Trigger Gemini if the score indicates a high risk (>= 6.0)
        if final_score >= 6.0:
            ai_advice = get_gemini_recommendation(final_score, data)
            response_data['recommendation'] = ai_advice

        return jsonify(response_data)

    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)