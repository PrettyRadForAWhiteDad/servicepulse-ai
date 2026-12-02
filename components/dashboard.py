import streamlit as st
import plotly.graph_objects as go
from services.metrics import dashboard_metrics, risk_items


def metric_card(label, value, delta=None):
    st.metric(label, value, delta)


def render_dashboard(context):
    st.header("Executive Dashboard")
    st.caption("Operational health overview calculated from the supplied synthetic weekly KPIs.")
    kpis = context["data"]["kpis"]
    metrics = dashboard_metrics(kpis)
    if kpis.empty:
        st.warning("No KPI data is available. Add data/weekly_kpis.csv and refresh.")
        return

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        metric_card("Current SLA attainment", f"{metrics['current_sla']:.1f}%",
                    f"{metrics['sla_change']:.1f} pp")
    with c2:
        metric_card("Open backlog", f"{metrics['backlog']}",
                    f"{metrics['backlog_change']:+d}")
    with c3:
        metric_card("Customer escalations", f"{metrics['escalations']}")
    with c4:
        metric_card("Average resolution", f"{metrics['resolution']:.1f} hrs")

    c5, c6 = st.columns(2)
    with c5:
        st.subheader("Top operational risks")
        for name, level, detail in risk_items(kpis):
            css = {"High": "risk-high", "Medium": "risk-medium", "Low": "risk-low"}[level]
            st.markdown(f'<span class="{css}"><strong>{level}</strong></span> · **{name}** — {detail}',
                        unsafe_allow_html=True)
    with c6:
        st.subheader("Additional indicators")
        metric_card("Reopened tickets", f"{metrics['reopened']}")

    chart1, chart2 = st.columns(2)
    with chart1:
        fig = go.Figure(go.Scatter(x=kpis["Week"], y=kpis["SLA Attainment"],
                                   mode="lines+markers", line=dict(color="#16858f")))
        fig.update_layout(title="SLA attainment trend", yaxis_ticksuffix="%",
                          height=280, margin=dict(l=20, r=20, t=50, b=20))
        st.plotly_chart(fig, use_container_width=True)
    with chart2:
        fig = go.Figure(go.Bar(x=kpis["Week"], y=kpis["Open Backlog"],
                               marker_color="#345b78"))
        fig.update_layout(title="Open backlog trend", height=280,
                          margin=dict(l=20, r=20, t=50, b=20))
        st.plotly_chart(fig, use_container_width=True)
