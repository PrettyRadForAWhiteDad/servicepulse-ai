import streamlit as st


def render_business_value(context):
    st.header("Business Value")
    st.subheader("Problem")
    st.write("Operational information is fragmented across tickets, escalations, KPI reports, meeting notes, and standard operating procedures.")
    st.subheader("Current-state workflow")
    st.write("Managers search multiple systems and documents, manually compare data, and prepare briefings before management decisions.")
    st.subheader("Proposed future-state workflow")
    st.write("A manager asks a natural-language question or reviews a dashboard, receives retrieved evidence and deterministic metrics, validates context, and approves a proposed action.")
    st.subheader("Why GenAI is appropriate")
    st.write("GenAI adds value by synthesizing heterogeneous text and structured evidence, explaining relationships, preparing executive prose, and enabling natural-language interaction. Calculations remain deterministic.")
    st.subheader("Expected benefits")
    st.markdown(
        "- Less time gathering and reconciling operational information.\n"
        "- Earlier visibility into risk conditions.\n"
        "- More consistent evidence and citations.\n"
        "- Faster preparation of executive briefings."
    )
    st.subheader("Human role")
    st.write("Managers validate evidence, assess causation, select actions, approve or reject proposals, and communicate decisions.")
    st.subheader("Risks and limitations")
    st.write("Hallucination, incomplete data, unsupported causation, outdated records, and prompt injection can affect results.")
    st.subheader("Hypothetical business case")
    st.metric("Potential annual productivity capacity", "$195,000")
    st.write("20 managers × 5 hours × $75 × 52 weeks × 50% = $195,000")
    st.caption("Potential productivity capacity, not guaranteed cash savings.")
    st.subheader("Pilot success metrics")
    st.markdown(
        "- Target: at least 50% reduction in executive-brief preparation time\n"
        "- Target: at least 95% factual-grounding accuracy\n"
        "- Target: at least 95% citation-support accuracy\n"
        "- Target: at least 90% known-risk detection\n"
        "- Target: less than 5% unsupported claims\n"
        "- Target: at least 4.0/5 usefulness rating\n"
        "- Target: at least 70% recommendation acceptance or positive disposition"
    )
