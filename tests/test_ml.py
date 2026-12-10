from fastapi.testclient import TestClient
from backend.main import app

def test_ml():
    with TestClient(app) as client:
        metrics = client.get("/ml/metrics").json()
        assert metrics["test_count"] == 250
        assert metrics["source"] == "synthetic"
        r = client.post("/ml/predict", json={})
        assert r.status_code == 200
        assert set(r.json()["prediction"]) == set(r.json()["reference"])
        assert client.post("/ml/predict", json={"mass_kg": 1}).status_code == 422
