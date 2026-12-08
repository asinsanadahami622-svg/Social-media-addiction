# 📱 Social Media Addiction Risk Prediction System

An AI-powered application that predicts a student's social media addiction risk score using personal and social media usage information.

The system combines Machine Learning with Google's Gemini AI to provide personalized recommendations for students who may be at higher risk of excessive social media use.

## 🚀 Key Features

- **Addiction Risk Prediction:** Predicts a social media addiction score using a trained Machine Learning pipeline.
- **Personalized AI Recommendations:** Uses Google Gemini AI to generate practical recommendations for higher-risk predictions.
- **Student Profile Analysis:** Considers age, social media platform usage, daily screen time, sleep duration, academic performance, and mental health self-score.
- **REST API:** Provides a Flask API endpoint for prediction requests.
- **JSON Responses:** Returns prediction results and recommendations in JSON format.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Flask | Backend API |
| Flask-CORS | Cross-origin communication |
| Pandas | Data processing |
| Scikit-learn | Machine Learning pipeline |
| Joblib | Loading the trained model |
| Google Gemini API | AI-generated recommendations |
| Jupyter Notebook | Data analysis and model development |

## 🧠 How It Works

1. The user provides student and social media usage information.
2. The Flask backend receives the input through a POST request.
3. The trained Machine Learning pipeline predicts an addiction score.
4. If the predicted score is 6.0 or higher, the application requests personalized advice from Google Gemini.
5. The API returns the predicted score and recommendation as a JSON response.

## 📊 Input Features

The application uses information such as:

- Age
- Most Used Social Media Platform
- Average Daily Usage Hours
- Sleep Hours Per Night
- Academic Performance Impact
- Mental Health Self-Score

## 🤖 AI Recommendation System

The application integrates **Google Gemini 2.5 Flash** to generate supportive and practical recommendations when the predicted score reaches the configured high-risk threshold.

The recommendations are based on the student's provided profile and usage habits.

## 📂 Project Structure

```text
Social-media-addiction/
│
├── Backend/
│   ├── Dataset/
│   ├── Saved Model/
│   │   └── social_media_addiction_model.pkl
│   ├── templates/
│   └── app.py
│
├── Notebook/
│   └── Social_media_addiction.ipynb
│
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/asinsanadahami622-svg/Social-media-addiction.git
