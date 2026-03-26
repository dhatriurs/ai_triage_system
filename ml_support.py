import joblib

model = joblib.load("model/triage_model.pkl")

def ml_support_prediction(features):
    try:
        return model.predict([features])[0]
    except:
        return "N/A"