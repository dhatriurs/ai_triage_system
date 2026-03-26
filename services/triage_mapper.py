def map_to_triage(label):
    if label == 0:
        return "GREEN", "Patient vitals are stable"
    elif label == 1:
        return "YELLOW", "Needs monitoring and medical attention"
    else:
        return "RED", "Critical condition detected"
