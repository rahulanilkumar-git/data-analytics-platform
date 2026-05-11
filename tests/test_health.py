def test_health_check(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.get_json()["status"] == "ok"


def test_openapi_available(client):
    response = client.get("/openapi.json")

    assert response.status_code == 200
    assert response.get_json()["info"]["title"] == "Data Analytics Platform API"
