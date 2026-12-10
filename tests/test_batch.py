import csv
import io
from fastapi.testclient import TestClient
from backend.batch import generate
from backend.main import app

def test_reproducible():
    assert generate(5, 42) == generate(5, 42)
    assert generate(5, 42) != generate(5, 43)
    assert all(r["source"] == "synthetic" for r in generate(5))

def test_csv():
    with TestClient(app) as client:
        r = client.post("/batch.csv", json={"count": 5, "seed": 42})
        assert r.status_code == 200
        assert len(list(csv.DictReader(io.StringIO(r.text)))) == 5
        assert client.post("/batch.csv", json={"count": 1001}).status_code == 422
