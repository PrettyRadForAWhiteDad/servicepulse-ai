from datetime import datetime
from pathlib import Path
import csv
import pandas as pd
import streamlit as st
from services.audit_logger import log_event

ROOT = Path(__file__).resolve().parent.parent
FEEDBACK = ROOT / "data" / "pilot_feedback.csv"


def render_feedback(context):
    st.header("Pilot Feedback")
    st.caption("Store non-sensitive pilot observations locally. Do not include personal or confidential information.")
    role = st.selectbox("Stakeholder role",
                        ["Operations Manager", "Service Delivery Lead", "Customer Success Lead",
                         "Executive Sponsor", "Data/Analytics", "Other"])
    scenario = st.text_input("Scenario tested")
    useful = st.slider("Was the response useful?", 1, 5, 4)
    accurate = st.slider("Was the response accurate?", 1, 5, 4)
    citations = st.slider("Were the citations helpful?", 1, 5, 4)
    improves = st.radio("Would this improve your current workflow?", ["Yes", "No"], horizontal=True)
    missing = st.text_area("What was missing?")
    improvements = st.text_area("What should be improved?")
    comments = st.text_area("Free-text comments")
    if st.button("Submit feedback", type="primary"):
        if not scenario.strip():
            st.error("Enter a scenario tested before submitting feedback.")
            return
        row = {
            "Timestamp": datetime.now().isoformat(timespec="seconds"),
            "Stakeholder Role": role,
            "Scenario Tested": scenario,
            "Response Useful": useful,
            "Response Accurate": accurate,
            "Citations Helpful": citations,
            "Improves Workflow": improves,
            "Missing": missing,
            "Improvements": improvements,
            "Comments": comments,
        }
        FEEDBACK.parent.mkdir(parents=True, exist_ok=True)
        exists = FEEDBACK.exists() and FEEDBACK.stat().st_size > 0
        try:
            with FEEDBACK.open("a", newline="", encoding="utf-8") as handle:
                try:
                    import fcntl
                    fcntl.flock(handle.fileno(), fcntl.LOCK_EX)
                    locked = True
                except (ImportError, AttributeError):
                    locked = False
                writer = csv.DictWriter(handle, fieldnames=row.keys())
                if not exists:
                    writer.writeheader()
                writer.writerow(row)
                handle.flush()
                if locked:
                    fcntl.flock(handle.fileno(), fcntl.LOCK_UN)
            st.success("Feedback submitted successfully.")
            log_event(
                f"Pilot feedback submitted for scenario: {scenario}",
                "Demo Mode" if context["demo_mode"] else "AI Mode",
                [],
                "Not Applicable",
                False,
                feedback=f"{role}|{scenario}|useful={useful}|accurate={accurate}|citations={citations}|improves={improves}",
            )
        except (OSError, csv.Error) as exc:
            st.error(f"Feedback could not be saved locally: {exc}")
    if FEEDBACK.exists():
        try:
            st.dataframe(pd.read_csv(FEEDBACK), use_container_width=True)
        except (pd.errors.EmptyDataError, OSError):
            st.info("No feedback records are available.")
