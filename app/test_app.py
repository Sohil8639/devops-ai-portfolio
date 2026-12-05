from app import app


def test_health():
    client = app.test_client()
    res = client.get("/health")
    assert res.status_code == 200
    assert res.get_json()["status"] == "broken"


def test_index():
    client = app.test_client()
    res = client.get("/")
    assert res.status_code == 200
    assert "message" in res.get_json()


def test_metrics_exposed():
    client = app.test_client()
    client.get("/")
    res = client.get("/metrics")
    assert res.status_code == 200
    assert b"app_requests_total" in res.data
