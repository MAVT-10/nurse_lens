from typing import Dict

from core.monitoring import merge_monitoring
from core.pathways import (
    build_combined_interpretation,
    confidence_label,
    determine_urgency,
    pathway_hits,
    score_pathways,
)
from core.priorities import (
    build_abcde_summary,
    build_missing_assessment,
    build_priorities,
    build_rationale,
)
from core.rules import detect_cues
from core.sbar import build_sbar


def analyze_case(data: Dict) -> Dict:
    cues, cue_details = detect_cues(data)
    scores = score_pathways(cues)
    ranked = sorted(scores.items(), key=lambda x: x[1], reverse=True)
    top_pathway, top_score = ranked[0]
    second_pathway, second_score = ranked[1]

    urgency, urgency_reasons = determine_urgency(cues, scores)
    hits = pathway_hits(cues)
    combined_label, interpretation_explanation = build_combined_interpretation(
        top_pathway, top_score, second_pathway, second_score
    )
    missing_assessment = build_missing_assessment(data, cues, top_pathway, urgency)
    abcde = build_abcde_summary(top_pathway, cues)
    merged_monitoring = merge_monitoring(top_pathway, second_pathway, top_score, second_score)

    return {
        "cues": cues,
        "cue_details": cue_details,
        "scores": scores,
        "top_pathway": top_pathway,
        "top_score": top_score,
        "second_pathway": second_pathway,
        "second_score": second_score,
        "urgency": urgency,
        "urgency_reasons": urgency_reasons,
        "confidence": confidence_label(top_score, second_score),
        "combined_label": combined_label,
        "interpretation_explanation": interpretation_explanation,
        "priorities": build_priorities(top_pathway, urgency),
        "rationales": build_rationale(top_pathway, cues),
        "monitoring": merged_monitoring,
        "sbar": build_sbar(data, top_pathway, urgency, cue_details),
        "hits": hits,
        "missing_assessment": missing_assessment,
        "abcde": abcde,
    }