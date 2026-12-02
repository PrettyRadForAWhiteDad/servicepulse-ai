import streamlit as st
from services.guardrails import validate_input


def render_analyze(context):
    st.header("Analyze")
    issue = st.text_input("Operational issue",
                          value="SLA decline associated with backlog and inventory exceptions")
    if st.button("Generate evidence-based analysis", type="primary"):
        valid, message = validate_input(issue)
        if not valid:
            st.error(message)
            return
        kpis = context["data"]["kpis"]
        escalations = context["data"]["escalations"]
        tickets = context["data"]["tickets"]
        if kpis.empty:
            st.warning("Insufficient evidence is available in the pilot knowledge base.")
            return
        latest = kpis.iloc[-1]
        prior = kpis.iloc[-2] if len(kpis) > 1 else latest
        st.subheader("Issue statement")
        st.write(issue)
        st.subheader("Known facts")
        st.markdown(
            f"- SLA attainment is {latest['SLA Attainment']:.1f}%.\n"
            f"- Open backlog is {int(latest['Open Backlog'])} items.\n"
            f"- Inventory exceptions total {int(latest['Inventory Exceptions'])}.\n"
            f"- Carrier delays total {int(latest['Carrier Delays'])}.\n"
            f"- The latest week is {latest['Week']}."
        )
        st.subheader("Relevant metrics")
        c1, c2, c3 = st.columns(3)
        c1.metric("SLA change", f"{latest['SLA Attainment'] - prior['SLA Attainment']:.1f} pp")
        c2.metric("Backlog change", f"{int(latest['Open Backlog'] - prior['Open Backlog']):+d}")
        c3.metric("Escalations", f"{int(latest['Customer Escalations'])}")
        st.subheader("Possible contributing factors")
        st.markdown(
            "- Inventory exception volume appears associated with the operational performance decline.\n"
            "- Carrier or fulfillment delay volume appears associated with backlog pressure.\n"
            "- The current data does not establish which factor, if any, caused the SLA decline."
        )
        st.subheader("Affected customers or services")
        if not escalations.empty:
            st.write(", ".join(sorted(escalations["Customer"].dropna().unique())))
        else:
            st.write("Insufficient evidence is available to identify affected customers.")
        st.subheader("Information gaps")
        st.markdown(
            "- Confirmed operational root cause\n"
            "- Severity or duration of Dallas or individual location disruptions, if applicable\n"
            "- Customer financial impact\n"
            "- Explicit confirmation of causal relationships"
        )
        st.subheader("Suggested investigation steps")
        st.markdown(
            "1. Compare inventory and carrier-delay records with ticket timestamps.\n"
            "2. Review SLA-breached tickets by customer, service, location, and assigned team.\n"
            "3. Have the responsible operations team validate possible contributing factors.\n"
            "4. Obtain management approval before communicating or acting."
        )
