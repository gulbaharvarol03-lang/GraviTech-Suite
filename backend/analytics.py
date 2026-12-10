"""Descriptive statistics for saved simulated experiments."""
from statistics import mean, median, pstdev

def analyze(rows, planet=None, landed=None):
    selected = [r for r in rows if (planet is None or r["inputs"]["planet"] == planet) and (landed is None or r["summary"]["landed"] == landed)]
    metrics = {}
    for name, extract in {
        "altitude_m": lambda r: r["summary"]["final_point"]["altitude_m"],
        "velocity_m_s": lambda r: r["summary"]["final_point"]["velocity_m_s"],
        "acceleration_m_s2": lambda r: r["summary"]["net_acceleration_m_s2"],
    }.items():
        values = [extract(r) for r in selected]
        metrics[name] = dict(mean=mean(values), median=median(values), min=min(values), max=max(values), std=pstdev(values)) if values else None
    return {"source": "simulation", "scope": "latest_100", "count": len(selected), "landed_count": sum(r["summary"]["landed"] for r in selected), "metrics": metrics, "experiments": selected}
