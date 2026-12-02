from services.data_loader import load_all


def test_data_counts_and_columns():
    data = load_all()
    assert len(data["tickets"]) >= 75
    assert len(data["escalations"]) >= 20
    assert len(data["kpis"]) >= 8
    assert "SLA Attainment" in data["kpis"].columns
