import csv
import random
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
DATA.mkdir(exist_ok=True)
random.seed(42)

customers = ["Northstar Retail", "Apex Manufacturing", "BlueWave Logistics",
             "Summit Health", "Harbor Foods", "Pioneer Energy", "Metro Financial",
             "Greenfield University", "Atlas Telecom", "Crescent Hotels"]
services = ["Order Fulfillment", "Field Service", "Cloud Hosting",
            "Network Operations", "Inventory Support", "Customer Support"]
locations = ["Dallas", "Chicago", "Atlanta", "Seattle", "Boston"]
teams = ["Fulfillment Ops", "Tier 2 Support", "Network Ops",
         "Field Response", "Inventory Control"]
categories = ["Inventory", "Carrier", "System", "Configuration", "Network", "Service Request"]

tickets = []
for i in range(252):
    num = i + 1001
    cohort_index = i % 84
    open_date = date(2026, 9, 21) + timedelta(days=cohort_index // 7)
    days = random.randint(1, 9)
    status = "Closed" if cohort_index < 68 else random.choice(["Open", "In Progress", "Pending"])
    close_date = open_date + timedelta(days=days) if status == "Closed" else ""
    category = categories[i % len(categories)]
    if i % 5 == 0:
        category = "Inventory"
    elif i % 7 == 0:
        category = "Carrier"
    target = random.choice([8, 12, 24, 48])
    actual = days * 24 + random.randint(-6, 18)
    breached = "Yes" if actual > target else "No"
    if cohort_index >= 60:
        breached = "Yes" if i % 3 != 0 else "No"
        actual += 12
    tickets.append({
        "Ticket ID": num,
        "Open Date": open_date.isoformat(),
        "Close Date": close_date.isoformat() if close_date else "",
        "Status": status,
        "Customer": customers[i % len(customers)],
        "Service": services[i % len(services)],
        "Location": locations[i % len(locations)],
        "Category": category,
        "Priority": random.choice(["P1", "P2", "P3", "P4"]),
        "Description": f"{category} issue affecting {services[i % len(services)].lower()} operations.",
        "Resolution": f"Resolved by {teams[i % len(teams)].lower()}." if status == "Closed" else "",
        "SLA Target": target,
        "SLA Actual": actual,
        "SLA Breached": breached,
        "Assigned Team": teams[i % len(teams)],
    })

with (DATA / "service_tickets.csv").open("w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=tickets[0].keys())
    writer.writeheader()
    writer.writerows(tickets)

escalations = []
for i in range(24):
    num = i + 1
    severity = "High" if i in (2, 5, 9, 12, 18, 21) else random.choice(["Medium", "Low"])
    customer = customers[(i * 3) % len(customers)]
    ticket = 1001 + (i * 3) % 252
    escalations.append({
        "Escalation ID": f"ESC-{num:03d}",
        "Customer": customer,
        "Date": (date(2026, 10, 19) + timedelta(days=i // 3)).isoformat(),
        "Related Ticket": f"{ticket}",
        "Severity": severity,
        "Issue": random.choice([
            "Repeated fulfillment delay", "Backlog impacting promised delivery",
            "Service interruption", "Recurring inventory exception",
            "Response time concern",
        ]),
        "Customer Impact": random.choice([
            "Delayed delivery or service response", "Operational disruption reported",
            "Reduced service visibility", "Increased manual coordination",
        ]),
        "Status": "Open" if i >= 18 else random.choice(["Open", "Under Review", "Monitoring"]),
        "Required Response": "Document owner and next response milestone under the customer escalation SOP.",
    })
escalations_path = DATA / "customer_escalations.csv"
if not escalations_path.exists():
    with escalations_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=escalations[0].keys())
        writer.writeheader()
        writer.writerows(escalations)

kpis = [
    ("2026-W40", 410, 128, 94.2, 18.1, 2, 8, 8, 3),
    ("2026-W41", 425, 134, 93.8, 18.5, 2, 9, 9, 4),
    ("2026-W42", 438, 141, 93.1, 19.2, 3, 10, 11, 5),
    ("2026-W43", 451, 149, 92.4, 20.1, 3, 11, 13, 6),
    ("2026-W44", 469, 158, 91.6, 21.4, 4, 12, 16, 8),
    ("2026-W45", 482, 167, 90.8, 22.6, 4, 14, 19, 9),
    ("2026-W46", 497, 179, 89.7, 24.2, 5, 16, 22, 11),
    ("2026-W47", 508, 192, 88.5, 25.8, 6, 18, 26, 13),
]
kpi_columns = ["Week", "Ticket Volume", "Open Backlog", "SLA Attainment",
               "Average Resolution Time", "Customer Escalations", "Reopened Tickets",
               "Inventory Exceptions", "Carrier Delays"]
with (DATA / "weekly_kpis.csv").open("w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(kpi_columns)
    writer.writerows(kpis)

feedback_columns = ["Timestamp", "Stakeholder Role", "Scenario Tested", "Response Useful",
                    "Response Accurate", "Citations Helpful", "Improves Workflow",
                    "Missing", "Improvements", "Comments"]
feedback_path = DATA / "pilot_feedback.csv"
if not feedback_path.exists():
    with feedback_path.open("w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerow(feedback_columns)
