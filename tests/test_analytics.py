def test_dashboard_metrics_empty(client):
    response = client.get("/api/analytics/dashboard")

    assert response.status_code == 200
    data = response.get_json()
    assert data["datasets"] == 0
    assert data["rows_processed"] == 0
    assert data["columns_processed"] == 0


def test_revenue_metrics_empty(client):
    response = client.get("/api/analytics/revenue")

    assert response.status_code == 200
    assert response.get_json()["revenue"]["total"] == 0
