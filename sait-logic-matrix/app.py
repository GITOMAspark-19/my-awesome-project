"""The SAIT Ultra-Instinctual Cross-Disciplinary Knowledge Core & Parametric CAD Suite."""

import json

import streamlit as st

from engine import SAITUnifiedLogicEngine

st.set_page_config(
    page_title="SAIT Knowledge Core & Parametric CAD Suite",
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
        white-space: pre-wrap; overflow-x: auto; max-height: 520px; overflow-y: auto;
    }
    .cadterm { border-color: #00bfff; color: #00bfff; }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("THE SAIT ULTRA-INSTINCTUAL KNOWLEDGE CORE")
st.caption(
    "24-course cross-disciplinary logic matrix · Statics & Structures · Geotechnical & "
    "Hydraulics · Quantity Surveying · Project Management · Legal & Safety · Surveying & "
    "Geomatics · Applied Sciences — one unbroken multi-variable feedback loop."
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
        height=280,
        help="Natural-language command containing span (m), load (kN), and soil condition.",
    )
    project_value = st.number_input(
        "Total Contract Value (CAD)", min_value=0.0, value=300000.0, step=10000.0
    )
    actual_days = st.number_input(
        "Allocated Project Schedule Days", min_value=0, value=68, step=1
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

            structural = json_view["STATICS_AND_STRUCTURES"]
            finance = json_view["QUANTITY_AND_FINANCE"]
            geo = json_view["GEOTECHNICAL_AND_HYDRAULICS"]
            legal = json_view["LEGAL_AND_SAFETY"]

            m1, m2, m3, m4 = st.columns(4)
            m1.metric("Profile", structural["CIVL 351 — Structural Steel Design"]["Selected Profile"])
            m2.metric("Bid Total", f"${finance['ESTM 360 — Cost Estimating & Tendering']['Bid Total incl. 15% OH&P (CAD)']:,.2f}")
            m3.metric("Footing", f"{geo['CIVL 326 — Foundation Engineering']['Footing Width (m)']} m")
            m4.metric("LD Assessed", f"${legal['CIVL 312 — Construction Law & Contracts']['Liquidated Damages Assessed (CAD)']:,.2f}")

            st.subheader("TERMINAL 1 — 24-COURSE CROSS-DISCIPLINARY JSON MATRIX")
            st.markdown(
                f"<div class='terminal'>{json.dumps(json_view, indent=2, ensure_ascii=False)}</div>",
                unsafe_allow_html=True,
            )

            st.subheader("TERMINAL 2 — UNIVERSAL CAD GENERATION & INJECTION SUITE")
            st.caption(
                "Multi-layered AutoCAD .SCR payload — Structural_Steel (C3) · "
                "Foundation_Concrete (C4) · Reinforcement_Rebar (C1) · "
                "Annotations_Dimensions (C7). Run in AutoCAD via the SCRIPT command."
            )
            st.markdown(f"<div class='terminal cadterm'>{scr_payload}</div>", unsafe_allow_html=True)
            st.download_button(
                "⬇ DOWNLOAD SCRIPT (.scr)",
                data=scr_payload,
                file_name="sait_matrix_payload.scr",
                mime="text/plain",
            )
    else:
        st.info("Awaiting master dictation. Enter a command and press EXECUTE.")
