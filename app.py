from flask import Flask, render_template, request
import joblib
import os
import pandas as pd
from datetime import datetime

app = Flask(__name__)

# ==========================================
# Base Directory
# ==========================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


# ==========================================
# Load ML Model Files
# ==========================================

model = joblib.load(
    os.path.join(BASE_DIR, "model.pkl")
)

scaler = joblib.load(
    os.path.join(BASE_DIR, "scaler.pkl")
)

features = joblib.load(
    os.path.join(BASE_DIR, "features.pkl")
)


# ==========================================
# Prediction History
# ==========================================

prediction_history = []


# ==========================================
# Home Page
# ==========================================

@app.route("/")
def home():

    return render_template("index.html")


# ==========================================
# Prediction Page
# ==========================================

@app.route("/predict", methods=["GET", "POST"])
def predict():

    if request.method == "GET":

        return render_template("predict.html")

    try:

        # ==================================
        # Get Form Data
        # ==================================

        form_data = {

            "age": float(
                request.form.get("age")
            ),

            "sex": request.form.get("sex"),

            "dataset": request.form.get("dataset"),

            "cp": request.form.get("cp"),

            "trestbps": float(
                request.form.get("trestbps")
            ),

            "chol": float(
                request.form.get("chol")
            ),

            "fbs": request.form.get("fbs"),

            "restecg": request.form.get("restecg"),

            "thalch": float(
                request.form.get("thalch")
            ),

            "exang": request.form.get("exang"),

            "oldpeak": float(
                request.form.get("oldpeak")
            ),

            "slope": request.form.get("slope"),

            "ca": float(
                request.form.get("ca")
            ),

            "thal": request.form.get("thal")
        }


        # ==================================
        # Validate Input
        # ==================================

        for key, value in form_data.items():

            if value is None or value == "":

                return render_template(

                    "result.html",

                    prediction="Error",

                    result="Error",

                    result_class="danger",

                    message=(
                        f"Please provide a value for {key}."
                    ),

                    probability=0,

                    confidence=0,

                    history=prediction_history
                )


        # ==================================
        # Create DataFrame
        # ==================================

        input_df = pd.DataFrame(
            [form_data]
        )


        # ==================================
        # Categorical Columns
        # ==================================

        categorical_columns = [

            "sex",
            "dataset",
            "cp",
            "fbs",
            "restecg",
            "exang",
            "slope",
            "thal"

        ]


        # ==================================
        # One-Hot Encoding
        # ==================================

        input_df = pd.get_dummies(

            input_df,

            columns=categorical_columns,

            drop_first=True
        )


        # ==================================
        # Match Training Features
        # ==================================

        input_df = input_df.reindex(

            columns=features,

            fill_value=0
        )


        # ==================================
        # Scale Input
        # ==================================

        scaled_data = scaler.transform(
            input_df
        )


        # ==================================
        # Make Prediction
        # ==================================

        prediction = model.predict(
            scaled_data
        )[0]


        # ==================================
        # Get Probabilities
        # ==================================

        probabilities = model.predict_proba(
            scaled_data
        )[0]


        # ==================================
        # Heart Disease Probability
        #
        # Class 0 = No Disease
        # Class 1 = Heart Disease
        # ==================================

        risk_probability = (
            probabilities[1] * 100
        )

        risk_probability = round(
            risk_probability,
            2
        )


        # ==================================
        # Model Confidence
        # ==================================

        confidence = max(
            probabilities
        ) * 100

        confidence = round(
            confidence,
            2
        )


        # ==================================
        # Result
        # ==================================

        if prediction == 1:

            result = "High Risk"

            result_class = "danger"

            message = (

                "The AI model predicts a higher "
                "risk pattern for heart disease. "
                "Please consult a qualified healthcare "
                "professional for proper evaluation."

            )

        else:

            result = "Low Risk"

            result_class = "safe"

            message = (

                "The AI model predicts a lower "
                "risk pattern for heart disease. "
                "Continue maintaining a healthy lifestyle "
                "and consult a healthcare professional "
                "when appropriate."

            )


        # ==================================
        # Save History
        # ==================================

        history_item = {

            "date": datetime.now().strftime(
                "%d-%m-%Y"
            ),

            "time": datetime.now().strftime(
                "%I:%M %p"
            ),

            "result": result,

            "probability": risk_probability,

            "confidence": confidence
        }


        prediction_history.append(
            history_item
        )


        # ==================================
        # Keep Latest 10 Predictions
        # ==================================

        if len(prediction_history) > 10:

            prediction_history.pop(0)


        # ==================================
        # Send Result to HTML
        # ==================================

        return render_template(

            "result.html",

            prediction=result,

            result=result,

            result_class=result_class,

            message=message,

            probability=risk_probability,

            confidence=confidence,

            history=prediction_history
        )


    # ======================================
    # Error Handling
    # ======================================

    except Exception as e:

        return render_template(

            "result.html",

            prediction="Error",

            result="Error",

            result_class="danger",

            message=(
                f"Something went wrong: {str(e)}"
            ),

            probability=0,

            confidence=0,

            history=prediction_history
        )


# ==========================================
# History Page
# ==========================================

@app.route("/history")
def history():

    return render_template(

        "result.html",

        prediction=None,

        result=None,

        result_class=None,

        message=None,

        probability=0,

        confidence=0,

        history=prediction_history
    )


# ==========================================
# Clear History
# ==========================================

@app.route("/clear-history")
def clear_history():

    prediction_history.clear()

    return render_template(

        "result.html",

        prediction=None,

        result=None,

        result_class=None,

        message=(
            "Prediction history cleared successfully."
        ),

        probability=0,

        confidence=0,

        history=prediction_history
    )


# ==========================================
# Run Flask Application
# ==========================================

if __name__ == "__main__":

    app.run(
        debug=True
    )