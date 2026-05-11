def test_create_and_list_task(client):
    payload = {
        "duty": "Data Processing",
        "task": "Transform",
        "subtask": "Normalize metadata",
        "owner": "Analytics Team",
    }

    create_response = client.post("/api/tasks", json=payload)
    list_response = client.get("/api/tasks")

    assert create_response.status_code == 201
    assert list_response.status_code == 200
    assert list_response.get_json()["tasks"][0]["subtask"] == "Normalize metadata"
