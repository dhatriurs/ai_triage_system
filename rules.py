def rule_based_predict(data):
    age = data["age"]
    chest_pain = data["chest_pain"]
    bp = data["blood_pressure"]
    hr = data["max_heart_rate"]
    glucose = data["glucose"]
    exercise_angina = data["exercise_angina"]
    hypertension = data["hypertension"]
    heart_disease = data["heart_disease"]

    # 🔴 RED – CRITICAL (Life-threatening)
    if (
        chest_pain >= 3 or
        bp >= 180 or
        glucose >= 250 or
        hr >= 180 or
        heart_disease == 1
    ):
        return "RED", "Critical condition detected. Immediate medical attention required."

    # 🟡 YELLOW – MODERATE (Needs monitoring)
    if (
        chest_pain == 2 or
        (140 <= bp < 180) or
        (140 <= glucose < 250) or
        exercise_angina == 1 or
        (60 <= age < 75) or
        hypertension == 1
    ):
        return "YELLOW", "Moderate risk detected. Continuous monitoring required."

    # 🟢 GREEN – STABLE
    return "GREEN", "Low risk. Patient vitals are stable."