import pytest
from backend.thermal import thermal

def test_no_cooling():
    r = thermal(10000, .2, 10000, 0, 20, 20, 60)
    assert r["final_temperature_c"] == pytest.approx(32)
    assert r["electrical_energy_kwh"] == pytest.approx(1/6)

def test_equilibrium():
    assert thermal(10000, .2, 10000, 50, 20, 60, 60)["final_temperature_c"] == pytest.approx(60)

def test_invalid():
    with pytest.raises(ValueError):
        thermal(10000, 2, 10000, 50, 20, 20, 60)
