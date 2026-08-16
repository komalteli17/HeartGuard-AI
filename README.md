# ❤️ HeartGuard AI

### AI-Powered Heart Disease Risk Prediction System

HeartGuard AI is a Machine Learning based web application designed to
analyze patient health parameters and predict heart disease risk patterns.

The system provides an easy-to-use healthcare interface where users can
enter health information and receive an AI-generated risk prediction,
probability score, and prediction history.

> ⚠️ **Disclaimer:** HeartGuard AI is an educational Machine Learning
> project and is not intended to provide medical diagnosis or replace
> professional medical advice.

---

## 🩺 About the Project

Heart disease is one of the major health concerns worldwide. Early
identification of potential risk patterns can encourage people to seek
professional medical evaluation.

HeartGuard AI uses a trained Machine Learning model to analyze selected
health parameters and classify the input into:

- 💚 **Low Risk**
- ❤️ **High Risk**

The application also displays the estimated heart disease probability
and stores recent prediction results in prediction history.

---

## ✨ Key Features

- 🤖 AI-based heart disease risk prediction
- ❤️ Low Risk / High Risk classification
- 📊 Heart disease probability score
- 🧠 Machine Learning powered prediction
- 📋 Prediction history
- 🗑️ Clear prediction history
- 🎨 Professional healthcare-themed UI
- ✨ Smooth CSS animations
- 📱 Responsive design
- 🔒 Local processing
- ⚡ Fast prediction results
- 🏠 Interactive home page
- 🩺 Patient health information form

---

## 🧠 Machine Learning Model

The project uses:

### K-Nearest Neighbors (KNN)

The trained model is stored using Joblib.

### Model Performance

**Accuracy: 86.41%**

The model uses feature scaling and categorical feature encoding before
making predictions.

---

## 📊 Input Parameters

The application analyzes parameters such as:

| Parameter | Description |
|---|---|
| Age | Patient age |
| Gender | Male / Female |
| Chest Pain Type | Type of chest pain |
| Resting Blood Pressure | Resting blood pressure |
| Cholesterol | Cholesterol level |
| Maximum Heart Rate | Maximum achieved heart rate |
| Fasting Blood Sugar | Blood sugar status |
| Resting ECG | ECG result |
| Exercise Induced Angina | Exercise-related angina |
| ST Depression | ST depression value |
| ST Slope | Slope of ST segment |
| Major Vessels | Number of major vessels |
| Thalassemia | Thalassemia result |
| Dataset Source | Dataset source |

---

## 🛠️ Technologies Used

### Frontend
- HTML5
- CSS3
- JavaScript

### Backend
- Python
- Flask

### Machine Learning
- Scikit-learn
- Pandas
- NumPy
- Joblib

### Development Tools
- VS Code
- Git
- GitHub

---

## 📂 Project Structure

```text
HeartGuard-AI/
│
├── app.py
├── train_model.py
├── model.pkl
├── scaler.pkl
├── features.pkl
├── requirements.txt
│
├── dataset/
│   └── heart.csv
│
├── templates/
│   ├── index.html
│   ├── predict.html
│   └── result.html
│
├── static/
│   ├── style.css
│   └── script.js
│
└── README.md
