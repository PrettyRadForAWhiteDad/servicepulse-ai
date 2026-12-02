from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent


def safe_read_csv(name, required_columns):
    path = ROOT / "data" / name
    if not path.exists():
        return pd.DataFrame(columns=required_columns)
    try:
        frame = pd.read_csv(path)
        missing = [column for column in required_columns if column not in frame.columns]
        if missing:
            return pd.DataFrame(columns=required_columns)
        return frame
    except (pd.errors.EmptyDataError, OSError):
        return pd.DataFrame(columns=required_columns)


def load_all():
    tickets = safe_read_csv("service_tickets.csv", [
        "Ticket ID", "Open Date", "Close Date", "Status", "Customer", "Service",
        "Location", "Category", "Priority", "Description", "Resolution",
        "SLA Target", "SLA Actual", "SLA Breached", "Assigned Team"])
    escalations = safe_read_csv("customer_escalations.csv", [
        "Escalation ID", "Customer", "Date", "Related Ticket", "Severity",
        "Issue", "Customer Impact", "Status", "Required Response"])
    kpis = safe_read_csv("weekly_kpis.csv", [
        "Week", "Ticket Volume", "Open Backlog", "SLA Attainment",
        "Average Resolution Time", "Customer Escalations", "Reopened Tickets",
        "Inventory Exceptions", "Carrier Delays"])
    feedback = safe_read_csv("pilot_feedback.csv", [
        "Timestamp", "Stakeholder Role", "Scenario Tested", "Response Useful",
        "Response Accurate", "Citations Helpful", "Improves Workflow",
        "Missing", "Improvements", "Comments"])
    return {
        "tickets": tickets,
        "escalations": escalations,
        "kpis": kpis,
        "feedback": feedback,
    }
