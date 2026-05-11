def test_powerbi_status_without_credentials(client):
    response = client.get("/api/powerbi/status")

    assert response.status_code == 200
    assert response.get_json()["configured"] is False


def test_powerbi_refresh_without_credentials(client):
    response = client.post("/api/powerbi/refresh")

    assert response.status_code == 400
    assert response.get_json()["status"] == "not_configured"


def test_azure_stats_without_credentials(client):
    response = client.get("/api/azure/stats")

    assert response.status_code == 400
    assert "Azure storage connection string" in response.get_json()["error"]
