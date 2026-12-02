import streamlit as st

from components.dashboard import render_dashboard
from components.ask import render_ask
from components.analyze import render_analyze
from components.brief import render_brief
from components.action_plan import render_action_plan
from components.evidence import render_evidence
from components.governance import render_governance
from components.feedback import render_feedback
from components.business_value import render_business_value
from services.data_loader import load_all
from services.retrieval import RetrievalEngine


st.set_page_config(page_title="ServicePulse AI", page_icon="S", layout="wide")

BANNER = "Pilot Environment | Synthetic Demonstration Data | Verify Before Acting"

st.markdown(
    "<style>"
    ".pilot-banner{background:#d9eef0;color:#12304a;text-align:center;padding:.55rem;"
    "font-weight:700;border-radius:.35rem;margin-bottom:.7rem}"
    ".risk-high{color:#b42318}.risk-medium{color:#b54708}.risk-low{color:#067647}"
    "</style>",
    unsafe_allow_html=True,
)
st.markdown(f'<div class="pilot-banner">{BANNER}</div>', unsafe_allow_html=True)


@st.cache_resource
def get_engine():
    data = load_all()
    return data, RetrievalEngine()


data, engine = get_engine()

with st.sidebar:
    st.title("ServicePulse AI")
    st.caption("From Operational Noise to Executive Action")
    page = st.radio(
        "Navigation",
        ["Overview", "Ask", "Analyze", "Brief", "Act", "Evidence",
         "Business Value", "Governance", "Pilot Feedback"],
        label_visibility="collapsed",
    )
    st.divider()
    demo_mode = st.toggle("Demo Mode", value=True,
                          help="Demo Mode uses deterministic data and templates without an API key.")
    ai_available = engine.ai_status()
    effective_demo_mode = demo_mode or not ai_available
    st.caption("**AI status:** " + ("AI Mode ready" if ai_available and not demo_mode else "Demo Mode"))
    if st.button("Reset demo"):
        for key in list(st.session_state.keys()):
            del st.session_state[key]
        st.rerun()

context = {"data": data, "engine": engine, "demo_mode": effective_demo_mode,
           "ai_available": ai_available}

if page == "Overview":
    render_dashboard(context)
elif page == "Ask":
    render_ask(context)
elif page == "Analyze":
    render_analyze(context)
elif page == "Brief":
    render_brief(context)
elif page == "Act":
    render_action_plan(context)
elif page == "Evidence":
    render_evidence(context)
elif page == "Business Value":
    render_business_value(context)
elif page == "Governance":
    render_governance(context)
else:
    render_feedback(context)
