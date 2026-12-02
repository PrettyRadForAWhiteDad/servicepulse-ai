import streamlit as st


def render_action_plan(context):
    st.header("Action Plan")
    st.warning("All proposed actions require human approval. This demonstration does not send emails or change external systems.")
    if "actions" not in st.session_state:
        st.session_state.actions = [
            {
                "action": "Validate inventory exception backlog and identify any repeated fulfillment constraints.",
                "role": "Operations manager", "priority": "High",
                "target": "Suggested: next operating cycle",                 "evidence": "[WEEKLY-KPI, 2026-W47]",
                "outcome": "Validated inventory findings and a prioritized investigation list",
                "status": "Pending Human Review",
            },
            {
                "action": "Review SLA-breached tickets and affected carrier-dependent services.",
                "role": "Service delivery lead", "priority": "High",
                "target": "Suggested: within the next planning period",
                "evidence": "[WEEKLY-KPI, 2026-W47], [SLA-MANAGEMENT-SOP, 3. SLA Review]",
                "outcome": "A documented list of review priorities",
                "status": "Pending Human Review",
            },
            {
                "action": "Confirm response requirements for active high-severity customer escalations.",
                "role": "Customer escalation lead", "priority": "Medium",
                "target": "Suggested: next escalation review",
                "evidence": "[ESC-003], [ESC-006], [CUSTOMER-ESCALATION-SOP, 2. Severity Assessment]",
                "outcome": "Validated responses and communication decisions",
                "status": "Pending Human Review",
            },
        ]
    for i, item in enumerate(st.session_state.actions):
        with st.expander(f"{item['priority']} · {item['action'][:80]}"):
            st.markdown(f"**Proposed action:** {item['action']}")
            st.markdown(f"**Suggested role:** {item['role']}")
            st.markdown(f"**Priority:** {item['priority']}")
            st.markdown(f"**Suggested target period:** {item['target']}")
            st.markdown(f"**Supporting evidence:** {item['evidence']}")
            st.markdown(f"**Expected outcome:** {item['outcome']}")
            st.markdown(f"**Approval status:** {item['status']}")
            c1, c2, c3 = st.columns(3)
            if c1.button("Approve", key=f"approve-{i}", use_container_width=True):
                st.session_state.actions[i]["status"] = "Approved"
                st.rerun()
            if c2.button("Reject", key=f"reject-{i}", use_container_width=True):
                st.session_state.actions[i]["status"] = "Rejected"
                st.rerun()
            if c3.button("Edit", key=f"edit-{i}", use_container_width=True):
                st.session_state[f"editing-{i}"] = True
            if st.session_state.get(f"editing-{i}", False):
                edited = st.text_area("Edit proposed action", item["action"], key=f"edittext-{i}")
                if st.button("Save edit", key=f"save-{i}"):
                    st.session_state.actions[i]["action"] = edited
                    st.session_state.actions[i]["status"] = "Pending Human Review"
                    st.session_state[f"editing-{i}"] = False
                    st.rerun()
