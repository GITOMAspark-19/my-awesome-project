"""The SAIT Cross-Disciplinary Logic Matrix — Streamlit dashboard shell."""

import json

import streamlit as st

from engine import SAITUnifiedLogicEngine

st.set_page_config(
    page_title="The SAIT Cross-Disciplinary Logic Matrix",
    page_icon="🏗️",
    layout="wide",
)

st.markdown(
    """
    <style>
    .stApp { background-color: #0d0d0d; color: #e6e6e6; }
    h1, h2, h3 { color: #ffb000; font-family: 'Courier New', monospace; letter-spacing: 1px; }
    .stTextArea textarea, .stNumberInput input {
        background-color: #111 !important; color: #00ff9c !important;
        font-family: 'Courier New', monospace; border: 1px solid #ffb000 !important;
    }
    .stButton>button {
        background-color: #ffb000; color: #000; font-weight: bold;
        border: none; width: 100%; font-family: 'Courier New', monospace;
    }
    .terminal {
        background-color: #050505; border: 1px solid #00ff9c; padding: 1rem;
        font-family: 'Courier New', monospace; color: #00ff9c;
        white-space: pre-wrap; overflow-x: auto; min-height: 200px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("THE SAIT CROSS-DISCIPLINARY LOGIC MATRIX")
st.caption(
    "STCS 200 · SMTL 246 · CIVL 351 · CIVL 226 · CIVL 326 · ESTM 262 · "
    "ESTM 360 · CIVL 356 · CIVL 312 · CIVL 315 · CIVL 201 · COMP 261 — "
    "one unbroken multi-variable feedback loop."
)

control_col, output_col = st.columns([1, 2], gap="large")

with control_col:
    st.header("CONTROL DECK")
    prompt = st.text_area(
        "Master Dictation Box",
        value=(
            "Optimize structural matrix over a span of 6.0m handling a "
            "concentrated load of 75kN built directly over soft_silt conditions."
        ),
        height=220,
        help="Natural-language command containing span (m), load (kN), and soil condition.",
    )
    project_value = st.number_input(
        "Total Contract Value (CAD)", min_value=0.0, value=300000.0, step=10000.0
    )
    actual_days = st.number_input(
        "Project Execution Timeline Days", min_value=0, value=68, step=1
    )
    execute = st.button("⚡ EXECUTE MASTER DICTATION")

with output_col:
    st.header("SYSTEM OUTPUTS")
    if execute:
        engine = SAITUnifiedLogicEngine()
        try:
            result = engine.execute_master_dictation(prompt, float(project_value), int(actual_days))
        except ValueError as exc:
            st.error(f"MATRIX FAULT: {exc}")
        else:
            scr_payload = result["AUTOCAD_SCRIPT_PAYLOAD"]
            json_view = {k: v for k, v in result.items() if k != "AUTOCAD_SCRIPT_PAYLOAD"}

            st.subheader("TERMINAL 1 — CROSS-DISCIPLINARY JSON MATRIX")
            st.markdown(
                f"<div class='terminal'>{json.dumps(json_view, indent=2, ensure_ascii=False)}</div>",
                unsafe_allow_html=True,
            )

            m1, m2, m3, m4 = st.columns(4)
            m1.metric("Profile", json_view["STRUCTURAL_METRICS"]["Selected Profile"])
            m2.metric("Cost (CAD)", f"${json_view['QUANTITY_TAKE_OFF']['Total Cost (CAD)']:,.2f}")
            m3.metric("Footing Width", f"{json_view['GEOTECHNICAL_ANALYSIS']['Footing Width (m)']} m")
            m4.metric("LD Assessed", f"${json_view['LEGAL_COMPLIANCE']['Liquidated Damages Assessed (CAD)']:,.2f}")

            st.subheader("TERMINAL 2 — AUTOCAD .SCR PARAMETRIC PAYLOAD")
            st.markdown(f"<div class='terminal'>{scr_payload}</div>", unsafe_allow_html=True)
            st.download_button(
                "⬇ DOWNLOAD .SCR PAYLOAD",
                data=scr_payload,
                file_name="sait_matrix_payload.scr",
                mime="text/plain",
            )
    else:
        st.info("Awaiting master dictation. Enter a command and press EXECUTE.")
