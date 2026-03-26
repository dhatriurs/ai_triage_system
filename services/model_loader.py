import pickle

def load_model():
    with open("model/triage_model.pkl", "rb") as f:
        return pickle.load(f)

def predict_triage_ml(model, features):
    return model.predict([features])[0]
