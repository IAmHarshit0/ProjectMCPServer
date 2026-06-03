import os
import json
import pickle
import numpy as np

# -----------------------------
# Load artifacts once
# -----------------------------

base_path = os.path.dirname(__file__)

columns_path = os.path.join(base_path, "JSON", "ColumnsHD.json")
scaler_path = os.path.join(base_path, "Pickle", "Scaler.pickle")
model_path = os.path.join(base_path, "Pickle", "Heart_Disease.pickle")

with open(columns_path, "r") as f:
    data_columns = json.load(f)["data_columns"]

with open(scaler_path, "rb") as f:
    scaler = pickle.load(f)

with open(model_path, "rb") as f:
    model = pickle.load(f)


# -----------------------------
# Prediction Function
# -----------------------------

def predict_heart_disease(
    age,
    blood_pressure,
    cholesterol,
    bmi,
    sleep_hours,
    triglyceride,
    blood_sugar,
    crp,
    homocysteine,
    gender,
    exercise_habits
):
    """
    Returns heart disease prediction results.
    """

    input_array = np.zeros(len(data_columns))

    input_array[0] = age
    input_array[1] = blood_pressure
    input_array[2] = cholesterol
    input_array[3] = bmi
    input_array[4] = sleep_hours
    input_array[5] = triglyceride
    input_array[6] = blood_sugar
    input_array[7] = crp
    input_array[8] = homocysteine

    # Gender Encoding

    if gender.lower() == "male":
        input_array[9] = 1
    else:
        input_array[9] = 0

    # Exercise Encoding

    if exercise_habits.lower() == "low":
        input_array[10] = 1
    else:
        input_array[10] = 0

    scaled_input = scaler.transform([input_array])

    probability = float(
        model.predict_proba(scaled_input)[:, 1][0]
    )

    threshold = 0.435

    prediction = int(
        probability > threshold
    )

    # Risk Band

    if probability < 0.30:
        risk_level = "Low"

    elif probability < 0.60:
        risk_level = "Moderate"

    else:
        risk_level = "High"

    return {
        "heart_disease_probability": round(
            probability * 100, 2
        ),
        "risk_level": risk_level,
        "prediction": prediction,
        "model_decision":
            "Positive for Heart Disease"
            if prediction == 1
            else "Negative for Heart Disease"
    }