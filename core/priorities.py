from typing import Dict, List


def build_priorities(pathway: str, urgency: str) -> List[str]:
    urgency_openers = {
        "Low": "Reassess systematically and continue close observation for any trend toward deterioration.",
        "Moderate": "Perform prompt focused reassessment and prepare to escalate if the pattern worsens.",
        "High": "Treat this as an urgent deterioration pattern requiring immediate reassessment and prompt escalation.",
        "Critical": "Treat this as a time-sensitive critical deterioration pattern requiring immediate escalation and continuous reassessment.",
    }

    common = [
        urgency_openers.get(urgency, "Reassess the patient in a structured manner."),
        "Assess airway, breathing, and circulation in a structured manner.",
        "Repeat and validate the full set of vital signs.",
        "Continue close observation and document key changes clearly.",
    ]

    escalation_line = {
        "Low": "Continue monitoring and escalate if new red flags appear or the patient trends downward.",
        "Moderate": "Escalate promptly if reassessment confirms worsening or additional red flags emerge.",
        "High": "Escalate immediately according to the clinical setting and local emergency pathway.",
        "Critical": "Activate the highest available escalation pathway immediately according to the clinical setting and local protocol.",
    }

    specific = {
        "Infection-related deterioration": {
            "Low": [
                "Review for possible infection source and repeat temperature and symptom assessment.",
                "Monitor hydration, urine output, and temperature trend.",
            ],
            "Moderate": [
                "Look for signs of infection source and worsening systemic deterioration.",
                "Prepare for prescribed investigations and intravenous therapy as ordered if escalation is required.",
                "Monitor perfusion, urine output, temperature trend, and mental status.",
            ],
            "High": [
                "Look for infection source while prioritizing deterioration recognition and rapid communication.",
                "Prepare immediately for prescribed investigations, intravenous access, and supportive therapy as ordered.",
                "Monitor perfusion, urine output, temperature trend, and mental status closely and serially.",
            ],
            "Critical": [
                "Prioritize rapid recognition of possible systemic infection with circulatory compromise.",
                "Prepare immediately for prescribed investigations, intravenous access, and urgent supportive therapy as ordered.",
                "Maintain continuous reassessment of perfusion, urine output, temperature trend, and mental status.",
            ],
        },
        "Hypovolemia / bleeding / shock concern": {
            "Low": [
                "Review for recent fluid or blood loss and monitor for new perfusion changes.",
                "Repeat blood pressure and pulse assessment.",
            ],
            "Moderate": [
                "Assess for visible or ongoing blood or fluid loss and signs of poor perfusion.",
                "Place the patient safely, maintain close hemodynamic observation, and prepare escalation if instability worsens.",
                "Prepare for prescribed fluid-related interventions as ordered.",
            ],
            "High": [
                "Assess immediately for visible or ongoing blood or fluid loss and poor perfusion.",
                "Maintain close hemodynamic observation and prepare urgent escalation.",
                "Prepare for prescribed fluid or blood-related interventions as ordered.",
            ],
            "Critical": [
                "Prioritize immediate recognition of possible shock and ongoing volume loss.",
                "Maintain continuous hemodynamic reassessment while urgent escalation is underway.",
                "Prepare immediately for prescribed fluid or blood-related interventions as ordered.",
            ],
        },
        "Respiratory compromise": {
            "Low": [
                "Reassess respiratory symptoms, oxygen saturation trend, and patient positioning.",
                "Monitor for increasing work of breathing or new desaturation.",
            ],
            "Moderate": [
                "Observe work of breathing, oxygen saturation trend, and chest symptoms closely.",
                "Position the patient to support breathing and prepare oxygen support if prescribed.",
                "Escalate if hypoxemia, cyanosis, or respiratory effort worsens.",
            ],
            "High": [
                "Observe work of breathing continuously and prioritize oxygenation reassessment.",
                "Position the patient to support breathing and prepare oxygen support immediately if prescribed.",
                "Escalate immediately for worsening hypoxemia, cyanosis, or respiratory fatigue.",
            ],
            "Critical": [
                "Treat the respiratory pattern as immediately unstable and prioritize oxygenation and ventilation assessment.",
                "Position for maximum breathing support and prepare urgent respiratory support according to orders and protocol.",
                "Maintain continuous monitoring for exhaustion, worsening hypoxemia, or inability to maintain breathing.",
            ],
        },
        "Hypoglycemia / acute neurologic change": {
            "Low": [
                "Recheck glucose and monitor for persistent symptoms or recurrence.",
                "Assess oral intake and contributing factors if safe and appropriate.",
            ],
            "Moderate": [
                "Confirm blood glucose promptly and reassess neurologic status frequently.",
                "Maintain patient safety and prepare prescribed hypoglycemia management.",
                "Escalate if symptoms persist or neurologic status worsens.",
            ],
            "High": [
                "Confirm blood glucose immediately and reassess neurologic status closely.",
                "Prioritize patient safety and prepare prescribed hypoglycemia management without delay.",
                "Escalate urgently if consciousness is reduced or symptoms persist.",
            ],
            "Critical": [
                "Treat this as an urgent neurologic safety issue with immediate reassessment of responsiveness and glucose.",
                "Maintain patient safety continuously and prepare prescribed hypoglycemia management immediately.",
                "Escalate at once for persistent decreased consciousness or severe symptoms.",
            ],
        },
        "Dehydration / fluid imbalance": {
            "Low": [
                "Review intake, output, and recent fluid losses.",
                "Monitor for worsening weakness, dizziness, or declining urine output.",
            ],
            "Moderate": [
                "Assess intake, output, fluid losses, mucosal dryness, and circulation status.",
                "Monitor urine output and blood pressure trend closely.",
                "Prepare for prescribed fluid replacement and reassessment.",
            ],
            "High": [
                "Assess fluid losses, intake, urine output, and circulation status urgently.",
                "Monitor urine output and blood pressure trend serially and closely.",
                "Prepare promptly for prescribed fluid replacement and reassessment.",
            ],
            "Critical": [
                "Treat this as severe fluid deficit with potential circulatory compromise.",
                "Maintain rapid reassessment of urine output, blood pressure trend, and perfusion.",
                "Prepare immediately for prescribed fluid replacement and urgent reassessment.",
            ],
        },
    }

    priorities = common[:]
    priorities.insert(3, escalation_line.get(urgency, "Escalate according to patient condition and local protocol."))
    priorities.extend(specific.get(pathway, {}).get(urgency, []))
    return priorities


def build_rationale(pathway: str, cues: List[str]) -> List[str]:
    rationales = []

    if pathway == "Infection-related deterioration":
        if "fever" in cues or "suspected_infection" in cues or "low_temperature" in cues:
            rationales.append("Temperature abnormality plus suspected infection raises concern for systemic infectious deterioration.")
        if "hypotension" in cues or "tachycardia" in cues:
            rationales.append("Hemodynamic abnormalities increase concern for circulatory compromise.")
        if "altered_mental_status" in cues:
            rationales.append("Mental status changes may indicate worsening deterioration and require urgent reassessment.")

    elif pathway == "Hypovolemia / bleeding / shock concern":
        if "recent_bleeding" in cues or "bleeding" in cues:
            rationales.append("Recent or active bleeding increases concern for intravascular volume loss.")
        if "cold_clammy_skin" in cues or "weak_thready_pulse" in cues:
            rationales.append("Poor perfusion signs support concern for circulatory instability.")
        if "hypotension" in cues:
            rationales.append("Low blood pressure suggests reduced circulating volume or shock progression.")

    elif pathway == "Respiratory compromise":
        if "dyspnea" in cues or "tachypnea" in cues:
            rationales.append("Increased work of breathing suggests respiratory distress.")
        if "hypoxemia" in cues or "severe_hypoxemia" in cues:
            rationales.append("Reduced oxygen saturation increases urgency because oxygen delivery may be impaired.")
        if "cyanosis" in cues or "accessory_muscle_use" in cues:
            rationales.append("Visible respiratory struggle is a high-priority clinical warning sign.")

    elif pathway == "Hypoglycemia / acute neurologic change":
        if "hypoglycemia" in cues or "severe_hypoglycemia" in cues:
            rationales.append("Low blood glucose can rapidly impair neurologic function and patient safety.")
        if "altered_mental_status" in cues:
            rationales.append("Mental status change raises concern for urgent neurologic compromise.")
        if "diabetes_history" in cues:
            rationales.append("A diabetes history increases the relevance of glucose-related deterioration.")

    elif pathway == "Dehydration / fluid imbalance":
        if "dry_mucosa" in cues or "poor_skin_turgor" in cues:
            rationales.append("Physical signs support possible fluid deficit.")
        if "oliguria" in cues:
            rationales.append("Reduced urine output may suggest worsening fluid imbalance or poor perfusion.")
        if "tachycardia" in cues or "hypotension" in cues or "borderline_hypotension" in cues:
            rationales.append("Vital sign changes suggest that dehydration may already be affecting circulation.")

    if not rationales:
        rationales.append("The selected pattern reflects the strongest match among the detected patient cues.")

    return rationales


def build_missing_assessment(data: Dict, cues: List[str], pathway: str, urgency: str) -> List[str]:
    prompts = []

    if data.get("spo2") >= 50 and pathway in ["Respiratory compromise", "Infection-related deterioration"]:
        prompts.append("Assess current oxygen delivery status, breath sounds, and work of breathing in more detail.")

    if pathway in ["Hypovolemia / bleeding / shock concern", "Dehydration / fluid imbalance", "Infection-related deterioration"]:
        prompts.append("Check urine output trend, peripheral perfusion, and capillary refill trend if not already tracked serially.")

    if "altered_mental_status" in cues:
        prompts.append("Clarify baseline neurologic status, onset of change, and reassess level of consciousness frequently.")

    if pathway == "Hypoglycemia / acute neurologic change":
        prompts.append("Recheck blood glucose after initial management and confirm whether the patient can swallow safely.")

    if pathway == "Hypovolemia / bleeding / shock concern":
        prompts.append("Estimate visible blood or fluid loss and determine whether bleeding is ongoing.")

    if pathway == "Infection-related deterioration":
        prompts.append("Clarify likely infection source, temperature trend, and whether cultures or prescribed investigations are pending.")

    if pathway == "Dehydration / fluid imbalance":
        prompts.append("Clarify recent intake, vomiting or diarrhea frequency, and cumulative fluid losses.")

    if urgency in ["High", "Critical"]:
        prompts.append("Repeat the full assessment promptly to detect deterioration trend rather than relying on a single snapshot.")

    return list(dict.fromkeys(prompts))


def build_abcde_summary(pathway: str, cues: List[str]) -> Dict[str, List[str]]:
    abcde = {
        "Airway": [],
        "Breathing": [],
        "Circulation": [],
        "Disability": [],
        "Exposure": [],
    }

    if pathway == "Respiratory compromise" or "dyspnea" in cues or "hypoxemia" in cues or "severe_hypoxemia" in cues:
        abcde["Breathing"].extend([
            "Assess respiratory rate, depth, and work of breathing.",
            "Check oxygen saturation trend and response to support if prescribed.",
        ])
    if "cyanosis" in cues or "accessory_muscle_use" in cues:
        abcde["Breathing"].append("Look for visible signs of respiratory fatigue or worsening distress.")

    if "hypotension" in cues or "tachycardia" in cues or pathway in ["Hypovolemia / bleeding / shock concern", "Infection-related deterioration", "Dehydration / fluid imbalance"]:
        abcde["Circulation"].extend([
            "Assess pulse quality, blood pressure trend, and peripheral perfusion.",
            "Review urine output and capillary refill if available.",
        ])

    if "altered_mental_status" in cues or pathway == "Hypoglycemia / acute neurologic change":
        abcde["Disability"].extend([
            "Reassess mental status and responsiveness.",
            "Check glucose and neurologic change trend where relevant.",
        ])

    if "fever" in cues or "low_temperature" in cues or pathway == "Infection-related deterioration":
        abcde["Exposure"].extend([
            "Check temperature trend and inspect for possible infection source or other external clues.",
        ])

    if not abcde["Airway"]:
        abcde["Airway"].append("Confirm airway patency and whether the patient can maintain it independently.")

    for key in abcde:
        if not abcde[key]:
            abcde[key].append("No major priority cue detected here, but reassessment is still required.")

    return abcde