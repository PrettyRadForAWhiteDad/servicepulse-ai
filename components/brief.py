import streamlit as st
import streamlit.components.v1 as components
from services.metrics import dashboard_metrics, risk_items


def render_brief(context):
    st.header("Executive Brief")
    kpis = context["data"]["kpis"]
    if kpis.empty:
        st.warning("Insufficient evidence is available to prepare a briefing.")
        return
    latest = kpis.iloc[-1]
    metrics = dashboard_metrics(kpis)
    risks = risk_items(kpis)
    if st.button("Generate executive briefing", type="primary"):
        text = f"""# Executive Briefing

**Reporting period:** {latest['Week']}

## BLUF
The available evidence indicates elevated operational risk, with SLA attainment at {metrics['current_sla']:.1f}% and an open backlog of {metrics['backlog']} items.

## Key developments
- SLA attainment changed by {metrics['sla_change']:.1f} percentage points from the prior week.
- Open backlog changed by {metrics['backlog_change']:+d} items.
- Customer escalations: {metrics['escalations']}.
- Inventory exceptions: {int(latest['Inventory Exceptions'])}.
- Carrier delays: {int(latest['Carrier Delays'])}.

## Top operational risks
""" + "\n".join(f"- {level}: {name} — {detail}" for name, level, detail in risks) + """

## Customer impact
The escalation records identify affected customers, but this pilot data does not quantify financial impact.

## Decisions required
- Which operations, inventory, and carrier investigations should be prioritized?
- Which proposed actions require human review and approval?

## Recommended actions
- Review SLA-breached tickets and backlog drivers.
- Validate inventory exception and carrier-delay patterns.
- Confirm escalation response requirements under the SOP.

## Evidence and citations
- [WEEKLY-KPI, {latest['Week']}]
- [CUSTOMER-ESCALATION-SOP, 2. Severity Assessment]
- [SLA-MANAGEMENT-SOP, 3. SLA Review]

## Assumptions
- KPI values are taken from the supplied synthetic weekly records.
- Relationships among backlog, inventory, carrier delays, and SLA are associations, not confirmed causes.

## Limitations
- The data is synthetic.
- Customer financial impact is not provided.
- Causation, owners, and deadlines require human validation.
"""
        st.markdown(text)
        st.code(text, language="markdown")
        components.html(
            """
            <button id="copy-brief" style="background:#16858f;color:white;border:0;
            border-radius:6px;padding:.55rem 1rem;font-weight:700;cursor:pointer;">
              Copy briefing
            </button>
            <script>
              document.getElementById("copy-brief").addEventListener("click", async () => {
                await navigator.clipboard.writeText(%s);
              });
            </script>
            """ % repr(text),
            height=45,
        )
        st.download_button("Download Markdown", data=text,
                           file_name=f"servicepulse_brief_{latest['Week']}.md",
                           mime="text/markdown")
