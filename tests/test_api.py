from fastapi.testclient import TestClient
from backend.main import app
from backend import database

def test_simulation_persists(tmp_path, monkeypatch):
    monkeypatch.setattr(database, "DB", tmp_path / "test.sqlite3")
    with TestClient(app) as client:
        response = client.post("/simulate", json={"planet": "mars", "mass_kg": 100, "thrust_newtons": 500, "initial_altitude_m": 10})
        assert response.status_code == 200
        result = response.json()
        assert abs(result["net_acceleration_m_s2"] - 1.29) < 1e-9
        assert result["validated_physics"] is False
        history = client.get("/experiments").json()
        assert history[0]["id"] == result["experiment_id"]
        assert history[0]["summary"]["final_point"] == result["points"][-1]

def test_dashboard():
    with TestClient(app) as client:
        assert client.get("/").status_code == 200
        assert "GraviTech Suite 1.0 RC" in client.get("/").text

def test_analytics(tmp_path, monkeypatch):
    monkeypatch.setattr(database, "DB", tmp_path / "analytics.sqlite3")
    with TestClient(app) as client:
        assert client.get("/analytics").json()["count"] == 0
        for planet in ("earth", "mars"):
            assert client.post("/simulate", json={"planet": planet, "initial_altitude_m": 10}).status_code == 200
        data = client.get("/analytics?planet=mars").json()
        assert data["count"] == 1
        assert data["metrics"]["altitude_m"]["std"] == 0
        assert client.get("/analytics?planet=invalid").status_code == 422

def test_reports(tmp_path, monkeypatch):
    monkeypatch.setattr(database, "DB", tmp_path / "reports.sqlite3")
    with TestClient(app) as client:
        assert client.get("/reports/pdf").content.startswith(b"%PDF")
        assert client.post("/simulate", json={"planet":"mars"}).status_code == 200
        pdf = client.get("/reports/pdf?planet=mars")
        assert pdf.status_code == 200
        assert pdf.content.startswith(b"%PDF")
        csv = client.get("/reports/csv?planet=mars")
        assert csv.status_code == 200
        assert "mars" in csv.text
        assert "mars" not in client.get("/reports/csv?planet=earth").text


def test_public_routes():
    with TestClient(app) as client:
        assert client.head("/").status_code == 200
        assert client.get("/favicon.ico").status_code == 200
        assert client.get("/logo.svg").status_code == 200
        assert client.get("/legacy").status_code == 404
        assert client.get("/health").json()["status"] == "ok"


def test_thermal_and_ml_endpoints():
    with TestClient(app) as client:
        heat = client.post("/thermal", json={"cooling_w_k":0}).json()
        assert abs(heat["final_temperature_c"]-32)<1e-8
        metrics = client.get("/ml/metrics").json()
        assert metrics["source"] == "synthetic"
        assert metrics["test_count"] == 250
        result = client.post("/ml/predict", json={})
        assert result.status_code == 200
        assert set(result.json()["prediction"]) == set(result.json()["reference"])
