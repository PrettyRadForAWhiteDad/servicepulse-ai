from services.data_loader import load_all
from services.metrics import dashboard_metrics


def test_latest_metrics():
    data = load_all()
    metrics = dashboard_metrics(data["kpis"])
    assert metrics["current_sla"] == 88.5
    assert metrics["sla_change"] == -1.2
    assert metrics["backlog"] == 192
    assert metrics["backlog_change"] == 13
