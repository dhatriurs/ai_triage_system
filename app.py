from pymongo import MongoClient
from datetime import datetime
from flask import Flask, render_template, request

app = Flask(__name__)

client = MongoClient("mongodb://localhost:27017/")
db = client["triage_system_db"]
collection = db["triage_records"]

# ---------------- RULE-BASED TRIAGE ----------------
def rule_based_predict(data):
    age = data["age"]
    chest_pain = data["chest_pain"]
    bp = data["blood_pressure"]
    hr = data["max_heart_rate"]
    glucose = data["glucose"]
    exercise_angina = data["exercise_angina"]
    hypertension = data["hypertension"]
    heart_disease = data["heart_disease"]

    # 🔴 RED – Critical
    if (
        chest_pain >= 3 or
        bp >= 180 or
        glucose >= 250 or
        hr >= 180 or
        heart_disease == 1
    ):
        return "RED", "Critical condition detected. Immediate medical attention required."

    # 🟡 YELLOW – Moderate
    if (
        chest_pain == 2 or
        (140 <= bp < 180) or
        (140 <= glucose < 250) or
        exercise_angina == 1 or
        (60 <= age < 75) or
        hypertension == 1
    ):
        return "YELLOW", "Moderate risk detected. Continuous monitoring required."

    # 🟢 GREEN – Stable
    return "GREEN", "Low risk. Patient vitals are stable."
# --------------------------------------------------


@app.route("/")
def home():
    return render_template("input.html")


@app.route("/predict", methods=["POST"])
def predict():
    data = {
        "age": float(request.form["age"]),
        "gender": int(request.form["gender"]),
        "chest_pain": int(request.form["chest_pain"]),
        "blood_pressure": float(request.form["blood_pressure"]),
        "cholesterol": float(request.form["cholesterol"]),
        "max_heart_rate": float(request.form["max_heart_rate"]),
        "exercise_angina": int(request.form["exercise_angina"]),
        "glucose": float(request.form["glucose"]),
        "skin_thickness": float(request.form["skin_thickness"]),
        "hypertension": int(request.form["hypertension"]),
        "heart_disease": int(request.form["heart_disease"]),
    }

    triage, reason = rule_based_predict(data)

    record = {
        "input_data": data,
        "triage": triage,
        "reason": reason,
        "created_at": datetime.now()
    }

    collection.insert_one(record)

    return render_template(
        "result.html",
        triage=triage,
        reason=reason,
        color=triage.lower()
    )


if __name__ == "__main__":
    app.run(debug=True)