"""Regression tests for the declared toy model."""
import pytest
from backend.physics_engine import SimulationInput, simulate


def test_hover_has_zero_acceleration():
    result = simulate(SimulationInput(mass_kg=100, thrust_newtons=981))
    assert result["net_acceleration_m_s2"] == pytest.approx(0)
    assert result["points"][-1]["altitude_m"] == pytest.approx(0)


def test_mars_upward_motion():
    result = simulate(SimulationInput(planet="mars", mass_kg=10, thrust_newtons=100, duration_s=2, step_s=.3))
    assert result["points"][-1]["time_s"] == pytest.approx(2)
    assert result["points"][-1]["altitude_m"] == pytest.approx(12.58)


def test_fall_reaches_ground():
    result = simulate(SimulationInput(thrust_newtons=0, initial_altitude_m=1, duration_s=5))
    assert result["landed"] is True
    assert result["points"][-1]["altitude_m"] == 0


@pytest.mark.parametrize("options", [{"mass_kg": 0}, {"planet": "venus"}, {"step_s": 0}, {"duration_s": 4000}])
def test_invalid_configuration(options):
    with pytest.raises(ValueError):
        simulate(SimulationInput(**options))
