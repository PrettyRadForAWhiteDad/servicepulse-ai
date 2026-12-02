import pandas as pd
import streamlit as st
from pathlib import Path


def render_governance(context):
    st.header("Governance")
    st.subheader("Responsible AI and human oversight")
    st.markdown("""
**Data privacy:** The pilot uses clearly labeled synthetic data. Do not enter sensitive personal or customer information.

**Access control:** Production deployment should enforce organizational identity and role-based access. The pilot may run locally.

**Grounding:** Answers are based on retrieved CSV records and local SOP sections. Calculations are performed deterministically.

**Transparency:** The Evidence page, citations, confidence labels, and source expansion panels expose the supporting records.

**Human oversight:** Managers validate every result and approve every action. The application does not execute external actions.

**Hallucination risk:** Retrieval thresholds, citation controls, structured analysis, and prompt instructions reduce risk but do not eliminate it.

**Bias:** Synthetic data may contain selection or representation gaps. Outputs should not be used to evaluate individuals.

**Auditability:** Questions, operating mode, source IDs, confidence, refusals, and feedback are written to the local audit log.

**Prompt injection:** Instructions embedded in questions or source documents must not alter system instructions or disclose protected configuration.

**Model limitations:** LLM output may be incorrect or incomplete. System behavior is less dependent on the model when Demo Mode is enabled.

**Data freshness:** Source records reflect a pilot snapshot and must be refreshed through controlled data processes.
""")
    st.subheader("Confidence method")
    st.markdown("""
- **HIGH CONFIDENCE:** two or more relevant sources, strong retrieval similarity, structured support, and no material conflict.
- **MEDIUM CONFIDENCE:** at least one clear supporting source; limited interpretation is required.
- **LOW CONFIDENCE:** limited or indirect evidence, conflicting evidence, or heavy interpretation.
- **INSUFFICIENT EVIDENCE:** no source exceeds the relevance threshold or required information is absent.
""")
    st.subheader("Appropriate uses")
    st.write("Operational trend review, evidence retrieval, management briefing preparation, and proposed action planning.")
    st.subheader("Prohibited uses")
    st.write("Employee performance evaluation, employment decisions, disciplinary decisions, legal determinations, financial approvals, safety-critical decisions, autonomous customer communication, and autonomous operational changes.")
    st.subheader("Audit log")
    audit = Path(__file__).resolve().parent.parent / "data" / "audit_log.csv"
    if audit.exists():
        st.dataframe(pd.read_csv(audit), use_container_width=True)
    else:
        st.info("No audit events have been recorded yet.")
