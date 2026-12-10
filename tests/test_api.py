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
        assert "GraviTech Suite 0.6" in client.get("/").text
