import streamlit as st


def render_evidence(context):
    st.header("Evidence Explorer")
    tab1, tab2, tab3, tab4 = st.tabs(["Tickets", "Escalations", "Weekly KPIs", "SOPs"])
    with tab1:
        frame = context["data"]["tickets"]
        if frame.empty:
            st.info("No ticket records are available.")
        else:
            search = st.text_input("Search by customer, issue, ID, category, or date", key="ticket-search")
            if search:
                mask = frame.astype(str).apply(
                    lambda col: col.str.contains(search, case=False, na=False)).any(axis=1)
                frame = frame[mask]
            categories = ["All"] + sorted(frame["Category"].dropna().astype(str).unique().tolist())
            selected_category = st.selectbox("Category", categories, key="ticket-category")
            if selected_category != "All":
                frame = frame[frame["Category"].astype(str) == selected_category]
            if frame.empty:
                st.info("No ticket records match the selected filters.")
            else:
                st.dataframe(frame, use_container_width=True)
    with tab2:
        frame = context["data"]["escalations"]
        if frame.empty:
            st.info("No escalation records are available.")
        else:
            search = st.text_input("Search escalations", key="escalation-search")
            if search:
                mask = frame.astype(str).apply(
                    lambda col: col.str.contains(search, case=False, na=False)).any(axis=1)
                frame = frame[mask]
            severities = ["All"] + sorted(frame["Severity"].dropna().astype(str).unique().tolist())
            severity = st.selectbox("Severity", severities, key="escalation-severity")
            if severity != "All":
                frame = frame[frame["Severity"].astype(str) == severity]
            st.dataframe(frame, use_container_width=True)
    with tab3:
        frame = context["data"]["kpis"]
        if frame.empty:
            st.info("No KPI records are available.")
        else:
            weeks = ["All"] + frame["Week"].astype(str).tolist()
            selected_week = st.selectbox("Week", weeks, key="kpi-week")
            if selected_week != "All":
                frame = frame[frame["Week"].astype(str) == selected_week]
            st.dataframe(frame, use_container_width=True)
    with tab4:
        from pathlib import Path
        kb = Path(__file__).resolve().parent.parent / "knowledge_base"
        for path in sorted(kb.glob("*.md")):
            with st.expander(path.name):
                st.markdown(path.read_text(encoding="utf-8"))
