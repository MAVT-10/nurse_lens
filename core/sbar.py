from typing import Dict, List


def build_sbar(data: Dict, pathway: str, urgency: str, cue_details: List[str]) -> str:
    patient = f"{data['age_group']} {data['sex'].lower()} patient in {data['setting'].lower()} setting"
    cue_text = ", ".join(cue_details[:6]) if cue_details else "multiple concerning findings"

    background_items = []
    if data.get("history"):
        background_items.append(", ".join(data["history"]).lower())
    if data.get("symptoms"):
        background_items.append(", ".join(data["symptoms"][:4]).lower())
    background = "; ".join(background_items) if background_items else "limited background information available"

    return (
        f"**Situation:** {patient} presenting with {cue_text}.\n\n"
        f"**Background:** {background}.\n\n"
        f"**Assessment:** Highest concern is **{pathway.lower()}** with **{urgency.lower()} urgency** based on the current cues.\n\n"
        f"**Recommendation:** Immediate reassessment, structured monitoring, prompt escalation when indicated, and preparation for prescribed interventions and investigations."
    )