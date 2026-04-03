from typing import Dict, List, Tuple


def detect_cues(data: Dict) -> Tuple[List[str], List[str]]:
    cues = []
    cue_details = []

    temp = data.get("temperature")
    hr = data.get("heart_rate")
    rr = data.get("resp_rate")
    sbp = data.get("sbp")
    spo2 = data.get("spo2")
    glucose = data.get("glucose")
    mental_status = data.get("mental_status")
    symptoms = data.get("symptoms", [])
    observations = data.get("observations", [])
    history = data.get("history", [])

    if temp >= 38.0:
        cues.append("fever")
        cue_details.append(f"Fever ({temp:.1f}°C)")
    if temp < 36.0:
        cues.append("low_temperature")
        cue_details.append(f"Low temperature ({temp:.1f}°C)")

    if hr > 100:
        cues.append("tachycardia")
        cue_details.append(f"Tachycardia ({hr}/min)")
    if hr >= 130:
        cues.append("marked_tachycardia")
        cue_details.append(f"Marked tachycardia ({hr}/min)")

    if rr > 22:
        cues.append("tachypnea")
        cue_details.append(f"Tachypnea ({rr}/min)")
    if rr >= 30:
        cues.append("severe_tachypnea")
        cue_details.append(f"Severe tachypnea ({rr}/min)")

    if sbp < 90:
        cues.append("hypotension")
        cue_details.append(f"Hypotension ({sbp} mmHg systolic)")
    elif sbp < 100:
        cues.append("borderline_hypotension")
        cue_details.append(f"Borderline low systolic blood pressure ({sbp} mmHg)")

    if spo2 < 92:
        cues.append("hypoxemia")
        cue_details.append(f"Hypoxemia (SpO₂ {spo2}%)")
    if spo2 < 90:
        cues.append("severe_hypoxemia")
        cue_details.append(f"Severe hypoxemia (SpO₂ {spo2}%)")

    if glucose < 70:
        cues.append("hypoglycemia")
        cue_details.append(f"Hypoglycemia ({glucose} mg/dL)")
    if glucose < 54:
        cues.append("severe_hypoglycemia")
        cue_details.append(f"Severe hypoglycemia ({glucose} mg/dL)")

    if mental_status in ["Confused", "Drowsy", "Unresponsive"]:
        cues.append("altered_mental_status")
        cue_details.append(f"Altered mental status ({mental_status.lower()})")
    if mental_status == "Unresponsive":
        cues.append("severely_reduced_consciousness")
        cue_details.append("Severely reduced consciousness")

    symptom_to_cue = {
        "Fever": ("fever_symptom", "Reported fever"),
        "Cough": ("cough", "Cough"),
        "Dyspnea": ("dyspnea", "Dyspnea"),
        "Pain": ("pain", "Pain"),
        "Weakness": ("weakness", "Weakness"),
        "Dizziness": ("dizziness", "Dizziness"),
        "Confusion": ("confusion_symptom", "Confusion reported"),
        "Bleeding": ("bleeding", "Bleeding"),
        "Sweating": ("sweating", "Sweating"),
        "Vomiting": ("vomiting", "Vomiting"),
        "Diarrhea": ("diarrhea", "Diarrhea"),
        "Reduced intake": ("reduced_intake", "Reduced intake"),
        "Decreased urine output": ("oliguria", "Decreased urine output"),
    }

    observation_to_cue = {
        "Pale": ("pallor", "Pallor"),
        "Cold clammy skin": ("cold_clammy_skin", "Cold clammy skin"),
        "Cyanosis": ("cyanosis", "Cyanosis"),
        "Productive cough": ("productive_cough", "Productive cough"),
        "Accessory muscle use": ("accessory_muscle_use", "Accessory muscle use"),
        "Dry mucous membranes": ("dry_mucosa", "Dry mucous membranes"),
        "Poor skin turgor": ("poor_skin_turgor", "Poor skin turgor"),
        "Weak thready pulse": ("weak_thready_pulse", "Weak thready pulse"),
        "Delayed capillary refill": ("delayed_capillary_refill", "Delayed capillary refill"),
    }

    history_to_cue = {
        "Suspected infection": ("suspected_infection", "Suspected infection history"),
        "Diabetes": ("diabetes_history", "Diabetes history"),
        "Recent bleeding": ("recent_bleeding", "Recent bleeding history"),
        "Poor oral intake": ("poor_oral_intake_history", "Poor oral intake history"),
        "Vomiting/diarrhea": ("fluid_loss_history", "Recent fluid loss history"),
        "Chronic lung disease": ("chronic_lung_disease", "Chronic lung disease history"),
    }

    for item in symptoms:
        if item in symptom_to_cue:
            cue, detail = symptom_to_cue[item]
            cues.append(cue)
            cue_details.append(detail)

    for item in observations:
        if item in observation_to_cue:
            cue, detail = observation_to_cue[item]
            cues.append(cue)
            cue_details.append(detail)

    for item in history:
        if item in history_to_cue:
            cue, detail = history_to_cue[item]
            cues.append(cue)
            cue_details.append(detail)

    return sorted(list(set(cues))), sorted(list(set(cue_details)))