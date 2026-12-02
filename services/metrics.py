def dashboard_metrics(kpis):
    if kpis.empty:
        return {
            "current_sla": None, "sla_change": None, "backlog": None,
            "backlog_change": None, "escalations": None,
            "resolution": None, "reopened": None,
        }
    latest = kpis.iloc[-1]
    prior = kpis.iloc[-2] if len(kpis) > 1 else latest
    return {
        "current_sla": float(latest["SLA Attainment"]),
        "sla_change": round(float(latest["SLA Attainment"] - prior["SLA Attainment"]), 1),
        "backlog": int(latest["Open Backlog"]),
        "backlog_change": int(latest["Open Backlog"] - prior["Open Backlog"]),
        "escalations": int(latest["Customer Escalations"]),
        "resolution": float(latest["Average Resolution Time"]),
        "reopened": int(latest["Reopened Tickets"]),
    }


def risk_items(kpis):
    if kpis.empty:
        return []
    latest = kpis.iloc[-1]
    prior = kpis.iloc[-2] if len(kpis) > 1 else latest
    risks = [
        ("SLA attainment", "High" if latest["SLA Attainment"] < 90 else "Medium",
         f"{latest['SLA Attainment']:.1f}% attainment"),
        ("Open backlog", "High" if latest["Open Backlog"] - prior["Open Backlog"] > 0 else "Medium",
         f"{int(latest['Open Backlog'])} open items"),
        ("Inventory exceptions", "High" if latest["Inventory Exceptions"] >= 20 else "Medium",
         f"{int(latest['Inventory Exceptions'])} exceptions"),
        ("Customer escalations", "High" if latest["Customer Escalations"] >= 5 else "Medium",
         f"{int(latest['Customer Escalations'])} escalations"),
        ("Carrier delays", "Medium" if latest["Carrier Delays"] > 0 else "Low",
         f"{int(latest['Carrier Delays'])} delays"),
    ]
    return sorted(risks, key=lambda row: ({"High": 0, "Medium": 1, "Low": 2}[row[1]], row[0]))[:3]
