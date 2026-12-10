"""Synthetic surrogate benchmark; never a hardware validation."""
from functools import lru_cache
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, root_mean_squared_error, r2_score
from .batch import generate

FEATURES = ("mass_kg", "thrust_newtons", "power_w", "loss_fraction", "cooling_w_k", "duration_s")
TARGETS = ("net_acceleration_m_s2", "final_altitude_m", "final_temperature_c")
PLANETS = ("earth", "mars", "moon")

def features(row):
    return [float(row[k]) for k in FEATURES] + [int(row["planet"] == p) for p in PLANETS]

@lru_cache(maxsize=1)
def trained():
    train, test = generate(1000, 42), generate(250, 43)
    x, xt = [features(r) for r in train], [features(r) for r in test]
    models, metrics = {}, {}
    for target in TARGETS:
        y, yt = [r[target] for r in train], [r[target] for r in test]
        model = RandomForestRegressor(n_estimators=80, random_state=42, n_jobs=1)
        model.fit(x, y)
        pred = model.predict(xt)
        baseline = [sum(y)/len(y)] * len(yt)
        metrics[target] = {"mae": float(mean_absolute_error(yt, pred)), "rmse": float(root_mean_squared_error(yt, pred)), "r2": float(r2_score(yt, pred)), "baseline_mae": float(mean_absolute_error(yt, baseline))}
        models[target] = model
    return models, {"source": "synthetic", "train_count": 1000, "test_count": 250, "train_seed": 42, "test_seed": 43, "metrics": metrics}

def predict(row):
    models, _ = trained()
    return {k: float(m.predict([features(row)])[0]) for k, m in models.items()}
