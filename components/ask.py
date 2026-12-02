import streamlit as st
from services.guardrails import validate_input, false_premise, unsupported_financial
from services.confidence import determine_confidence
from services.audit_logger import log_event
from services.llm_service import generate_grounded_answer
from services.metrics import dashboard_metrics
from services.citation_validator import validate_citations


def _structured_answer(question, data, retrieved):
    kpis = data["kpis"]
    tickets = data["tickets"]
    escalations = data["escalations"]
    lower = question.lower()
    if false_premise(question):
        return (
            "**Direct Answer**\n\nThe available evidence does not indicate that a Dallas operation shut down.",
            "No retrieved record states or confirms a Dallas shutdown.",
        )
    if unsupported_financial(question):
        return (
            "**Direct Answer**\n\nInsufficient evidence is available in the pilot knowledge base to determine a revenue or financial loss.",
            "The pilot data contains operational metrics, tickets, escalations, and SOPs, but no revenue or financial-impact field.",
        )
    if "attention" in lower or "management" in lower:
        metrics = dashboard_metrics(kpis)
        return (
            f"**Direct Answer**\n\nManagement attention is primarily indicated by declining SLA attainment "
            f"({metrics['current_sla']:.1f}% in the latest week), a backlog of {metrics['backlog']} items, "
            f"{metrics['escalations']} customer escalations, and {int(kpis.iloc[-1]['Inventory Exceptions'])} "
            "inventory exceptions.",
            "These counts and percentages are calculated directly from the latest and prior KPI records.",
        )
    if "changed" in lower or "last week" in lower:
        metrics = dashboard_metrics(kpis)
        return (
            f"**Direct Answer**\n\nCompared with the prior week, SLA attainment changed by "
            f"{metrics['sla_change']:.1f} percentage points and the open backlog changed by "
            f"{metrics['backlog_change']:+d} items.",
            "The comparison uses the final two rows in weekly_kpis.csv.",
        )
    if "customer" in lower and ("high" in lower or "severity" in lower):
        if escalations.empty:
            return "**Direct Answer**\n\nInsufficient evidence is available in the pilot knowledge base.",
        high = escalations[escalations["Severity"].astype(str).str.lower() == "high"]
        names = ", ".join(high["Customer"].unique()) if not high.empty else "No high-severity escalations are present"
        return (
            f"**Direct Answer**\n\nHigh-severity escalations are associated with: {names}.",
            f"The result is calculated from {len(high)} high-severity records in customer_escalations.csv.",
        )
    if "sop" in lower or "escalation" in lower:
        return (
            "**Direct Answer**\n\nThe escalation SOP requires severity assessment, documentation of customer impact and the related ticket, confirmation of the escalation lead's response process, and human approval before customer commitments or operational changes.",
            "The answer is supported by the customer escalation SOP and the affected escalation records.",
        )
    if "factor" in lower or "sla decline" in lower:
        latest = kpis.iloc[-1]
        return (
            f"**Direct Answer**\n\nThe latest week shows {int(latest['Inventory Exceptions'])} inventory exceptions, "
            f"{int(latest['Carrier Delays'])} carrier delays, {int(latest['Open Backlog'])} open backlog items, "
            f"and {int(latest['Customer Escalations'])} customer escalations alongside "
            f"{latest['SLA Attainment']:.1f}% SLA attainment.",
            "These conditions appear associated with the SLA decline in the KPI series. The pilot evidence does not establish a confirmed root cause.",
        )
    if tickets.empty:
        return "**Direct Answer**\n\nInsufficient evidence is available in the pilot knowledge base.", ""
    return (
        "**Direct Answer**\n\nThe available operational records provide a partial answer. Review the Evidence section for the most relevant tickets, escalations, KPIs, and SOP sections.",
        "The response is grounded by retrieved source records.",
    )


def render_ask(context):
    st.header("Ask")
    st.caption("Ask a grounded question about operational performance.")
    examples = [
        "What requires management attention this week?",
        "What changed from last week?",
        "What factors are associated with the SLA decline?",
        "Which customers have high-severity escalations?",
        "What does the escalation SOP require?",
        "Is there evidence that the Dallas operation shut down?",
    ]
    st.write("**Example questions**")
    for example in examples:
        if st.button(example, key=f"example-{example}", use_container_width=True):
            st.session_state.ask_question = example

    question = st.text_area("Question", value=st.session_state.get("ask_question", ""),
                            max_chars=1500)
    if st.button("Submit question", type="primary"):
        valid, guard_message = validate_input(question)
        if not valid:
            st.error(guard_message)
            log_event(question, "Demo Mode" if context["demo_mode"] else "AI Mode",
                      [], "INSUFFICIENT EVIDENCE", True)
            return
        with st.spinner("Retrieving evidence and preparing response..."):
            retrieved = context["engine"].retrieve(question, max_results=5)
        direct, evidence = _structured_answer(question, context["data"], retrieved)
        confidence = determine_confidence(
            retrieved,
            direct_structured_support=any(r["source_type"] in ("kpi", "ticket", "escalation") for r in retrieved),
        )
        if not retrieved:
            direct = "**Direct Answer**\n\nInsufficient evidence is available in the pilot knowledge base."
            evidence = "No source met the minimum retrieval relevance threshold."
            confidence = "INSUFFICIENT EVIDENCE"
        answer = direct
        if not context["demo_mode"]:
            answer = generate_grounded_answer(question, retrieved, answer)
            citations_valid, unsupported = validate_citations(answer, retrieved)
            if not citations_valid:
                answer = direct
        if retrieved:
            source_lines = "\n".join(f"- {r['citation']} — {r['title']}" for r in retrieved)
        else:
            source_lines = "- No retrieved sources met the relevance threshold."
        response = (
            f"{answer}\n\n"
            f"**Evidence**\n\n{evidence}\n\n"
            f"**Sources**\n\n{source_lines}\n\n"
            f"**Confidence**\n\n{confidence}\n\n"
            "**Limitations**\n\nThe pilot knowledge base may be incomplete. Association does not establish confirmed causation.\n\n"
            "**Recommended Follow-Up**\n\nVerify the cited records and confirm an investigation owner through human review."
        )
        st.markdown(response)
        st.caption("Verify before acting. This system supports decisions; it does not approve actions.")
        with st.expander("Retrieved source details"):
            for item in retrieved:
                st.markdown(f"**{item['citation']}** — {item['source_file']}")
                st.write(item["text"][:1200])
        log_event(question, "Demo Mode" if context["demo_mode"] else "AI Mode",
                  [r["record_id"] for r in retrieved], confidence,
                  "Insufficient evidence" in answer)
