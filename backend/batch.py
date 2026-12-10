"""Reproducible synthetic experiments, not measured hardware data."""
from random import Random
from .physics_engine import SimulationInput, simulate
from .thermal import thermal

def generate(count=100, seed=42):
    if not 1 <= count <= 1000:
        raise ValueError("count must be between 1 and 1000")
    rng = Random(seed)
    rows = []
    for i in range(count):
        planet = rng.choice(["earth", "mars", "moon"])
        mass = rng.uniform(50, 500)
        force = rng.uniform(0, 5000)
        power = rng.uniform(1000, 100000)
        loss = rng.uniform(.05, .5)
        cooling = rng.uniform(0, 500)
        duration = rng.uniform(5, 60)
        motion = simulate(SimulationInput(planet=planet, mass_kg=mass, thrust_newtons=force, initial_altitude_m=10, duration_s=duration, step_s=.5))
        heat = thermal(power, loss, 10000, cooling, 20, 20, duration)
        rows.append({"sample": i+1, "seed": seed, "source": "synthetic", "planet": planet, "mass_kg": mass, "thrust_newtons": force, "power_w": power, "loss_fraction": loss, "cooling_w_k": cooling, "duration_s": duration, "net_acceleration_m_s2": motion["net_acceleration_m_s2"], "final_altitude_m": motion["points"][-1]["altitude_m"], "landed": motion["landed"], "final_temperature_c": heat["final_temperature_c"], "electrical_energy_kwh": heat["electrical_energy_kwh"]})
    return rows
