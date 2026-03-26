import joblib
import numpy as np

model = joblib.load("model/triage_model.pkl")

def predict_triage(features):
    features = np.array(features).reshape(1, -1)
    risk_score = model.predict(features)[0]

    # Map ML output → triage color
    if risk_score >= 2:
        return "RED", "High risk – immediate attention required"
    elif risk_score == 1:
        return "YELLOW", "Moderate risk – needs monitoring"
    else:
        return "GREEN", "Low risk – stable condition"
