from typing import List


def build_monitoring(pathway: str) -> List[str]:
    common = ["Trend of vital signs", "Mental status", "Documentation of change"]

    pathway_specific = {
        "Infection-related deterioration": ["Temperature trend", "Urine output", "Perfusion status"],
        "Hypovolemia / bleeding / shock concern": ["Blood pressure trend", "Pulse quality", "Signs of ongoing blood loss"],
        "Respiratory compromise": ["Oxygen saturation", "Respiratory effort", "Breath sounds or cough pattern"],
        "Hypoglycemia / acute neurologic change": ["Blood glucose", "Level of consciousness", "Response to intervention"],
        "Dehydration / fluid imbalance": ["Intake and output", "Mucosal hydration", "Urine output"],
    }
    return common + pathway_specific.get(pathway, [])


def merge_monitoring(primary: str, secondary: str, top_score: int, second_score: int) -> List[str]:
    primary_items = build_monitoring(primary)
    if second_score <= 0 or (top_score - second_score) > 1:
        return primary_items

    secondary_items = build_monitoring(secondary)
    merged = []
    for item in primary_items + secondary_items:
        if item not in merged:
            merged.append(item)
    return merged