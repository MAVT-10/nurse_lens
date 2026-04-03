from typing import Dict, List, Tuple

from core.helpers import humanize

PATHWAY_RULES = {
    "Infection-related deterioration": {
        "fever": 2,
        "fever_symptom": 1,
        "tachycardia": 2,
        "tachypnea": 2,
        "hypotension": 3,
        "altered_mental_status": 3,
        "suspected_infection": 3,
        "productive_cough": 2,
        "cough": 1,
        "oliguria": 2,
        "delayed_capillary_refill": 2,
        "low_temperature": 2,
    },
    "Hypovolemia / bleeding / shock concern": {
        "recent_bleeding": 3,
        "bleeding": 3,
        "hypotension": 3,
        "borderline_hypotension": 1,
        "tachycardia": 2,
        "marked_tachycardia": 2,
        "weak_thready_pulse": 3,
        "cold_clammy_skin": 2,
        "pallor": 2,
        "dizziness": 1,
        "weakness": 1,
        "delayed_capillary_refill": 2,
    },
    "Respiratory compromise": {
        "dyspnea": 3,
        "tachypnea": 2,
        "severe_tachypnea": 2,
        "hypoxemia": 3,
        "severe_hypoxemia": 4,
        "cyanosis": 3,
        "accessory_muscle_use": 3,
        "cough": 1,
        "productive_cough": 1,
        "chronic_lung_disease": 1,
        "altered_mental_status": 2,
    },
    "Hypoglycemia / acute neurologic change": {
        "hypoglycemia": 4,
        "severe_hypoglycemia": 5,
        "altered_mental_status": 3,
        "severely_reduced_consciousness": 4,
        "sweating": 2,
        "weakness": 1,
        "tachycardia": 1,
        "diabetes_history": 2,
        "confusion_symptom": 2,
    },
    "Dehydration / fluid imbalance": {
        "dry_mucosa": 3,
        "poor_skin_turgor": 3,
        "tachycardia": 2,
        "borderline_hypotension": 2,
        "hypotension": 2,
        "oliguria": 3,
        "weakness": 1,
        "reduced_intake": 2,
        "poor_oral_intake_history": 2,
        "fluid_loss_history": 3,
        "vomiting": 2,
        "diarrhea": 2,
        "dizziness": 1,
    },
}


def score_pathways(cues: List[str]) -> Dict[str, int]:
    scores = {}
    for pathway, rule_map in PATHWAY_RULES.items():
        scores[pathway] = sum(rule_map.get(cue, 0) for cue in cues)
    return scores


def pathway_hits(cues: List[str]) -> Dict[str, List[str]]:
    hits = {}
    for pathway, rule_map in PATHWAY_RULES.items():
        hits[pathway] = [humanize(cue) for cue in cues if cue in rule_map]
    return hits


def determine_urgency(cues: List[str], scores: Dict[str, int]) -> Tuple[str, List[str]]:
    reasons = []
    severity_points = 0

    critical_cues = {
        "severely_reduced_consciousness": 4,
        "severe_hypoxemia": 4,
        "hypotension": 3,
        "severe_hypoglycemia": 4,
        "marked_tachycardia": 2,
        "severe_tachypnea": 2,
        "altered_mental_status": 3,
        "cyanosis": 3,
    }

    for cue, pts in critical_cues.items():
        if cue in cues:
            severity_points += pts
            reasons.append(humanize(cue))

    top_score = max(scores.values()) if scores else 0
    severity_points += min(top_score // 2, 6)

    if severity_points >= 10:
        return "Critical", reasons
    if severity_points >= 7:
        return "High", reasons
    if severity_points >= 4:
        return "Moderate", reasons
    return "Low", reasons


def confidence_label(top_score: int, second_score: int) -> str:
    gap = top_score - second_score
    if top_score == 0:
        return "Low pattern confidence"
    if gap >= 5:
        return "Strong primary pattern match"
    if gap >= 2:
        return "Moderate primary pattern match"
    return "Mixed / overlapping pattern match"


def build_combined_interpretation(
    top_pathway: str, top_score: int, second_pathway: str, second_score: int
) -> Tuple[str, str]:
    gap = top_score - second_score

    if top_score == 0:
        return (
            "No strong pathway detected",
            "The current input does not strongly match any single deterioration pathway. Continue structured reassessment and gather more data.",
        )

    if gap <= 1 and second_score > 0:
        combined = f"{top_pathway} + {second_pathway}"
        explanation = (
            f"This case shows a mixed pattern. The strongest overlap is between **{top_pathway}** and **{second_pathway}**, "
            f"so the nurse should think in parallel rather than treating it as a single-domain problem."
        )
        return combined, explanation

    if gap <= 3 and second_score > 0:
        explanation = (
            f"The main pattern is **{top_pathway}**, but there is meaningful overlap with **{second_pathway}**. "
            f"Reassessment should keep both concerns in view."
        )
        return top_pathway, explanation

    explanation = (
        f"The dominant pattern is **{top_pathway}** with limited overlap from other pathways based on the current cues."
    )
    return top_pathway, explanation