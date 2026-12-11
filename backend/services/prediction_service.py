import numpy as np
from backend.models.load_model import model


def predict_stroke(data):

    features = np.array([
        data["gender"],
        data["age"],
        data["hypertension"],
        data["heart_disease"],
        data["ever_married"],
        data["work_type"],
        data["Residence_type"],
        data["avg_glucose_level"],
        data["bmi"],
        data["smoking_status"]
    ]).reshape(1, -1)

    prediction = model.predict(features)[0]
    probability = model.predict_proba(features)[0][1]

    if probability < 0.3:
        risk = "Low"
    elif probability < 0.7:
        risk = "Moderate"
    else:
        risk = "High"

    return {
        "prediction": int(prediction),
        "probability": float(probability),
        "risk_level": risk
    }