def preprocess(form):
    return [
        float(form["age"]),
        int(form["gender"]),
        int(form["chest_pain"]),
        float(form["bp"]),
        float(form["cholesterol"]),
        float(form["max_hr"]),
        int(form["exercise_angina"]),
        float(form["glucose"]),
        float(form["skin_thickness"])
    ]
