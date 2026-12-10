"""Lumped thermal model for an assumed electrical load, independent of thrust."""
from math import exp, expm1, isfinite

def thermal(power_w, loss_fraction, capacity_j_k, cooling_w_k, ambient_c, initial_c, duration_s):
    values = (power_w, loss_fraction, capacity_j_k, cooling_w_k, ambient_c, initial_c, duration_s)
    if not all(isfinite(v) for v in values):
        raise ValueError("thermal inputs must be finite")
    if power_w < 0 or not 0 <= loss_fraction <= 1 or capacity_j_k <= 0 or cooling_w_k < 0 or duration_s < 0:
        raise ValueError("invalid thermal parameters")
    heat = power_w * loss_fraction
    if cooling_w_k == 0:
        final = initial_c + heat * duration_s / capacity_j_k
    else:
        x = cooling_w_k * duration_s / capacity_j_k
        final = ambient_c + (initial_c - ambient_c) * exp(-x) + heat / cooling_w_k * (-expm1(-x))
    return {"electrical_energy_kwh": power_w * duration_s / 3600000,
            "heat_generated_j": heat * duration_s, "final_temperature_c": final,
            "peak_temperature_c": max(initial_c, final),
            "model": "assumed_load_lumped_thermal_v1", "validated_hardware": False}
