import streamlit as st

from core.engine import analyze_case
from core.helpers import format_bp
from data.sample_cases import SAMPLE_CASES

st.set_page_config(page_title="NurseLens", page_icon="🩺", layout="wide")

st.title("🩺 NurseLens")
st.subheader("Clinical Reasoning Simulator for Acute Patient Deterioration")
st.caption(
    "Educational prototype only. This tool is not for diagnosis, treatment decisions, or real-world clinical deployment."
)

with st.sidebar:
    st.header("Demo options")
    selected_sample = st.selectbox("Load a sample case", ["Custom case"] + list(SAMPLE_CASES.keys()))
    teaching_mode = st.toggle("Teaching mode", value=True)
    show_logic = st.toggle("Show pathway logic details", value=False)

if selected_sample != "Custom case":
    default = SAMPLE_CASES[selected_sample]
else:
    default = {
        "age_group": "Adult",
        "sex": "Female",
        "setting": "Ward",
        "symptoms": [],
        "temperature": 37.0,
        "heart_rate": 88,
        "resp_rate": 18,
        "sbp": 120,
        "dbp": 80,
        "spo2": 98,
        "glucose": 100,
        "mental_status": "Alert",
        "observations": [],
        "history": [],
    }

col1, col2 = st.columns(2)

with col1:
    st.markdown("### Patient profile")
    age_group = st.selectbox(
        "Age group",
        ["Child", "Adolescent", "Adult", "Middle-aged", "Older adult"],
        index=["Child", "Adolescent", "Adult", "Middle-aged", "Older adult"].index(default["age_group"]),
    )
    sex = st.selectbox("Sex", ["Female", "Male"], index=["Female", "Male"].index(default["sex"]))
    setting = st.selectbox(
        "Care setting",
        ["Ward", "Emergency", "Outpatient", "Home/Community"],
        index=["Ward", "Emergency", "Outpatient", "Home/Community"].index(default["setting"]),
    )

    symptoms = st.multiselect(
        "Symptoms",
        [
            "Fever", "Cough", "Dyspnea", "Pain", "Weakness", "Dizziness",
            "Confusion", "Bleeding", "Sweating", "Vomiting", "Diarrhea",
            "Reduced intake", "Decreased urine output",
        ],
        default=default["symptoms"],
    )

    observations = st.multiselect(
        "Nursing observations",
        [
            "Pale", "Cold clammy skin", "Cyanosis", "Productive cough",
            "Accessory muscle use", "Dry mucous membranes", "Poor skin turgor",
            "Weak thready pulse", "Delayed capillary refill",
        ],
        default=default["observations"],
    )

    history = st.multiselect(
        "Relevant history",
        [
            "Suspected infection", "Diabetes", "Recent bleeding",
            "Poor oral intake", "Vomiting/diarrhea", "Chronic lung disease",
        ],
        default=default["history"],
    )

with col2:
    st.markdown("### Assessment data")
    temperature = st.number_input("Temperature (°C)", min_value=30.0, max_value=45.0, value=float(default["temperature"]), step=0.1)
    heart_rate = st.number_input("Heart rate (/min)", min_value=20, max_value=250, value=int(default["heart_rate"]), step=1)
    resp_rate = st.number_input("Respiratory rate (/min)", min_value=5, max_value=80, value=int(default["resp_rate"]), step=1)
    sbp = st.number_input("Systolic blood pressure (mmHg)", min_value=40, max_value=250, value=int(default["sbp"]), step=1)
    dbp = st.number_input("Diastolic blood pressure (mmHg)", min_value=20, max_value=150, value=int(default["dbp"]), step=1)
    spo2 = st.number_input("Oxygen saturation (%)", min_value=50, max_value=100, value=int(default["spo2"]), step=1)
    glucose = st.number_input("Blood glucose (mg/dL)", min_value=20, max_value=600, value=int(default["glucose"]), step=1)
    mental_status = st.selectbox(
        "Mental status",
        ["Alert", "Restless", "Confused", "Drowsy", "Unresponsive"],
        index=["Alert", "Restless", "Confused", "Drowsy", "Unresponsive"].index(default["mental_status"]),
    )

if st.button("Run clinical reasoning", type="primary"):
    case_data = {
        "age_group": age_group,
        "sex": sex,
        "setting": setting,
        "symptoms": symptoms,
        "temperature": temperature,
        "heart_rate": heart_rate,
        "resp_rate": resp_rate,
        "sbp": sbp,
        "dbp": dbp,
        "spo2": spo2,
        "glucose": glucose,
        "mental_status": mental_status,
        "observations": observations,
        "history": history,
    }

    result = analyze_case(case_data)

    st.markdown("---")
    st.markdown("## Results")

    if result["urgency"] == "Critical":
        st.error("Critical urgency pattern detected. Immediate escalation and structured reassessment are indicated within the learning logic of this simulator.")
    elif result["urgency"] == "High":
        st.warning("High urgency pattern detected. Prompt escalation and close monitoring are indicated within the learning logic of this simulator.")
    elif result["urgency"] == "Moderate":
        st.info("Moderate urgency pattern detected. Close reassessment and organized clinical follow-up are indicated within the learning logic of this simulator.")
    else:
        st.success("Low urgency pattern detected based on the current inputs, although ongoing reassessment still matters.")

    a, b, c, d = st.columns(4)
    a.metric("Highest concern pathway", result["top_pathway"])
    b.metric("Urgency level", result["urgency"])
    c.metric("Secondary overlap", result["second_pathway"])
    d.metric("Pattern confidence", result["confidence"])

    summary_tab, priorities_tab, abcde_tab, sbar_tab, teaching_tab = st.tabs(
        ["Summary", "Priorities", "ABCDE", "SBAR", "Teaching"]
    )

    with summary_tab:
        st.markdown("### Patient snapshot")
        st.write(
            f"**Profile:** {age_group} {sex.lower()} patient in {setting.lower()} setting  \n"
            f"**Vital signs:** Temp {temperature:.1f}°C | HR {heart_rate}/min | RR {resp_rate}/min | BP {format_bp(sbp, dbp)} | SpO₂ {spo2}% | Glucose {glucose} mg/dL  \n"
            f"**Mental status:** {mental_status}"
        )

        st.markdown("### Detected cues")
        if result["cue_details"]:
            for item in result["cue_details"]:
                st.write(f"- {item}")
        else:
            st.write("No major abnormal cues were detected from the current inputs.")

        st.markdown("### Pathway ranking")
        for pathway, score in sorted(result["scores"].items(), key=lambda x: x[1], reverse=True):
            st.write(f"**{pathway}**: {score}")

        st.markdown("### Primary interpretation")
        st.write(f"Main pathway result: **{result['top_pathway']}**")
        st.write(f"Secondary overlap: **{result['second_pathway']}**")
        st.write(f"Combined interpretation: **{result['combined_label']}**")
        st.write(f"Interpretation strength: **{result['confidence']}**.")
        st.write(result["interpretation_explanation"])

    with priorities_tab:
        st.markdown("### Immediate nursing priorities")
        st.caption(f"These priorities are adjusted for a **{result['urgency']}** urgency pattern.")
        for i, item in enumerate(result["priorities"], start=1):
            st.write(f"{i}. {item}")

        st.markdown("### Why these priorities matter")
        for item in result["rationales"]:
            st.write(f"- {item}")

        st.markdown("### Monitoring focus")
        for item in result["monitoring"]:
            st.write(f"- {item}")

        st.markdown("### Escalation context")
        if result["urgency_reasons"]:
            st.write("Urgency increased because of: " + ", ".join(result["urgency_reasons"]))
        else:
            st.write("No major single critical trigger dominated the urgency score, but the overall pattern still informed the result.")

        st.markdown("### Missing / next assessment needed")
        for item in result["missing_assessment"]:
            st.write(f"- {item}")

    with abcde_tab:
        st.markdown("### ABCDE-focused reassessment view")
        for domain, items in result["abcde"].items():
            st.markdown(f"**{domain}**")
            for item in items:
                st.write(f"- {item}")

        st.markdown("### Missing / next assessment needed")
        for item in result["missing_assessment"]:
            st.write(f"- {item}")

    with sbar_tab:
        st.markdown("### SBAR handover summary")
        st.markdown(result["sbar"])

        st.markdown("### Copy-ready note")
        st.code(result["sbar"].replace("**", ""), language="markdown")

    with teaching_tab:
        if teaching_mode:
            st.markdown("### Teaching note")
            st.info(
                "This simulator uses transparent rule-based logic to organize patient cues into likely concern domains and priority nursing actions. It is designed for learning about clinical prioritization, not for replacing clinical judgment."
            )

            st.markdown("### What pushed the top pathway")
            top_hits = result["hits"].get(result["top_pathway"], [])
            if top_hits:
                for item in top_hits:
                    st.write(f"- {item}")
            else:
                st.write("No specific pathway hits were recorded.")

            st.markdown("### Reflection prompts")
            st.write("- Which cue made this case feel most urgent?")
            st.write("- Would you escalate immediately or continue focused reassessment first?")
            st.write("- What information is still missing that would strengthen your clinical judgment?")
        else:
            st.write("Teaching mode is off.")

        if show_logic:
            st.markdown("### Pathway logic details")
            for pathway, hits in result["hits"].items():
                st.write(f"**{pathway}**")
                if hits:
                    st.write(", ".join(hits))
                else:
                    st.write("No matching pathway cues.")
else:
    st.markdown("---")
    st.markdown("### What this refined prototype does")
    st.write(
        "NurseLens simulates how a nurse might organize assessment cues during acute patient deterioration. "
        "It detects red flags, ranks likely concern pathways, shows overlap, explains why a pathway was prioritized, and generates a structured SBAR handover."
    )

    st.markdown("### Included pathways")
    st.write(
        "- Infection-related deterioration\n"
        "- Hypovolemia / bleeding / shock concern\n"
        "- Respiratory compromise\n"
        "- Hypoglycemia / acute neurologic change\n"
        "- Dehydration / fluid imbalance"
    )

    st.markdown("### What changed in this refinement")
    st.write(
        "- More explicit cue details with values\n"
        "- Pattern confidence label\n"
        "- Secondary overlap output\n"
        "- Tabbed results view\n"
        "- Copy-ready SBAR note\n"
        "- Teaching mode and logic visibility\n"
        "- Missing / next assessment prompts\n"
        "- ABCDE reassessment view"
    )