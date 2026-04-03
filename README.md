# NurseLens

**NurseLens** is a nurse-centered clinical reasoning simulator for **acute patient deterioration**.

It is an educational portfolio project designed to show how structured, transparent logic can help organize patient assessment cues into:

- likely clinical concern pathways
- urgency level
- immediate nursing priorities
- monitoring focus
- ABCDE reassessment prompts
- SBAR handover summaries

Rather than trying to act like a diagnostic system, NurseLens focuses on a more realistic question:

> **How can clinical cues be organized in a structured way so that deterioration is less likely to be overlooked?**

---

# Project Purpose

Many healthcare portfolio projects stop at prediction.

NurseLens was built from a different angle: not just to “predict” a condition, but to simulate how a nurse might **prioritize, reassess, escalate, and communicate** when a patient begins to deteriorate.

The project is especially centered on:

- structured clinical thinking
- nurse-oriented prioritization
- recognition of overlapping deterioration patterns
- transparent, explainable logic instead of black-box outputs

This makes it less of a generic machine learning demo and more of a **clinical reasoning prototype**.

---

# Why I Built This

As someone with a nursing background and an interest in healthcare technology, I wanted to create a project that felt closer to actual clinical reality.

In real settings, especially busy wards or high-pressure environments, patient deterioration can involve:

- multiple abnormal cues appearing at once
- overlap between several clinical concerns
- the need for rapid reassessment
- the need for clear communication and prioritization

NurseLens explores how a digital tool could support that thinking process in a structured way.

It is not meant to replace clinicians.  
It is meant to demonstrate how technology can help **organize attention** around important cues.

---

# What the App Does

The user enters structured patient information such as:

- age group
- care setting
- symptoms
- nursing observations
- vital signs
- mental status
- selected clinical history

The app then generates:

- detected abnormal cues
- pathway ranking
- urgency level
- primary and overlapping concern patterns
- nursing priorities adjusted by urgency
- monitoring focus
- missing / next assessment prompts
- ABCDE reassessment view
- SBAR handover summary

---

# Included Clinical Pathways

Version 1 includes 5 deterioration pathways:

1. **Infection-related deterioration**
2. **Hypovolemia / bleeding / shock concern**
3. **Respiratory compromise**
4. **Hypoglycemia / acute neurologic change**
5. **Dehydration / fluid imbalance**

These pathways were chosen because they are:

- clinically familiar
- relevant to nursing assessment
- suitable for structured reasoning logic
- realistic for a rule-based prototype

---

# Key Features

## 1. Transparent cue detection
The app converts raw inputs into recognized clinical cues such as:

- fever
- tachycardia
- hypotension
- tachypnea
- hypoxemia
- altered mental status
- hypoglycemia

## 2. Rule-based pathway scoring
Rather than using a black-box model, NurseLens uses transparent scoring rules to estimate which deterioration pathway best matches the current case.

## 3. Overlap-aware interpretation
Clinical cases are often messy. A patient may show signs of both infection-related deterioration and respiratory compromise, for example.

NurseLens therefore includes:

- dominant pathway interpretation
- secondary overlap detection
- combined interpretation for mixed-pattern cases

## 4. Urgency-adjusted nursing priorities
The app changes its output depending on whether the case appears:

- low urgency
- moderate urgency
- high urgency
- critical urgency

This makes the outputs feel more clinically realistic than a single fixed recommendation set.

## 5. Missing / next assessment prompts
One of the most important parts of real clinical reasoning is recognizing what is **still missing**.

NurseLens therefore highlights additional assessment needs such as:

- urine output trend
- work of breathing
- baseline neurologic status
- possible infection source
- ongoing blood or fluid loss

## 6. ABCDE reassessment view
The app organizes reassessment prompts into:

- Airway
- Breathing
- Circulation
- Disability
- Exposure

## 7. SBAR summary generation
The simulator creates a structured SBAR-style summary to demonstrate how clinical reasoning can connect directly to communication.

---

# Tech Stack

- **Python**
- **Streamlit**
- **Rule-based clinical logic**

This project intentionally uses a transparent logic-based approach rather than a machine learning model, because interpretability matters a lot in healthcare-oriented tools.

---

# Project Structure

```bash
nurselens/
├── app.py
├── README.md
├── requirements.txt
├── .gitignore
├── core/
│   ├── __init__.py
│   ├── engine.py
│   ├── helpers.py
│   ├── monitoring.py
│   ├── pathways.py
│   ├── priorities.py
│   ├── rules.py
│   └── sbar.py
└── data/
    └── sample_cases.py
```

---

# Author: MAVTO, RN
