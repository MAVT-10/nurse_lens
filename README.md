# NurseLens

**NurseLens** is a nurse-centered clinical reasoning simulator for acute patient deterioration.

It is designed as an **educational portfolio project** that demonstrates how structured rule-based logic can organize patient cues into:
- likely concern pathways
- urgency level
- immediate nursing priorities
- monitoring focus
- ABCDE reassessment prompts
- SBAR handover summaries

## Important disclaimer
This is an educational prototype only.
It is **not** a diagnostic tool, **not** a treatment tool, and **not** intended for real-world clinical deployment.

## Included pathways
- Infection-related deterioration
- Hypovolemia / bleeding / shock concern
- Respiratory compromise
- Hypoglycemia / acute neurologic change
- Dehydration / fluid imbalance

## Tech stack
- Python
- Streamlit
- Rule-based clinical logic

## Project structure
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