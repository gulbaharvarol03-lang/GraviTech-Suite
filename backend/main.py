"""Local FastAPI service for reproducible experimental simulations."""
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pathlib import Path
from . import database
from pydantic import BaseModel, Field
from .physics_engine import SimulationInput, simulate

app = FastAPI(title="GraviTech Simulation API", version="1.0.0rc1")


class SimulationRequest(BaseModel):
    planet: str = "earth"
    mass_kg: float = Field(default=100.0, gt=0)
    thrust_newtons: float = Field(default=981.0, ge=0)
    initial_velocity_m_s: float = 0.0
    initial_altitude_m: float = Field(default=0.0, ge=0)
    duration_s: float = Field(default=10.0, gt=0, le=3600)
    step_s: float = Field(default=0.1, ge=0.001)


@app.get("/health")
def health():
    return {"status": "ok", "model": "hypothetical_constant_thrust_1d_v1"}


@app.post("/simulate")
def run_simulation(req: SimulationRequest):
    try:
        result = simulate(SimulationInput(**req.model_dump()))
        result["experiment_id"] = database.save(req.model_dump(), result)
        return result
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc


@app.get("/experiments")
def experiments():
    return database.history()


@app.head("/", include_in_schema=False)
@app.get("/", include_in_schema=False)
def dashboard():
    return FileResponse(Path(__file__).resolve().parents[1] / "frontend" / "simulation.html")


@app.get("/favicon.ico", include_in_schema=False)
@app.get("/logo.svg", include_in_schema=False)
def logo():
    return FileResponse(Path(__file__).resolve().parents[1] / "frontend" / "logo.svg", media_type="image/svg+xml")


from .thermal import thermal

class ThermalRequest(BaseModel):
    power_w: float = Field(default=10000, ge=0, le=10000000)
    loss_fraction: float = Field(default=0.2, ge=0, le=1)
    capacity_j_k: float = Field(default=10000, ge=1, le=1e9)
    cooling_w_k: float = Field(default=50, ge=0, le=1e6)
    ambient_c: float = Field(default=20, ge=-273.15, le=1000)
    initial_c: float = Field(default=20, ge=-273.15, le=1000)
    duration_s: float = Field(default=60, ge=0, le=3600)

@app.post("/thermal")
def run_thermal(req: ThermalRequest):
    try:
        return thermal(**req.model_dump())
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc


import csv
import io
from fastapi.responses import Response
from .batch import generate

class BatchRequest(BaseModel):
    count: int = Field(default=100, ge=1, le=1000)
    seed: int = Field(default=42, ge=0, le=2147483647)

@app.post("/batch.csv")
def batch_csv(req: BatchRequest):
    rows = generate(req.count, req.seed)
    stream = io.StringIO()
    writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
    writer.writeheader()
    writer.writerows(rows)
    return Response(stream.getvalue(), media_type="text/csv", headers={"Content-Disposition": "attachment; filename=gravitech-synthetic.csv"})


from typing import Literal
from .ml import trained, predict

class PredictionRequest(BaseModel):
    planet: Literal["earth", "mars", "moon"] = "earth"
    mass_kg: float = Field(default=100, ge=50, le=500)
    thrust_newtons: float = Field(default=981, ge=0, le=5000)
    power_w: float = Field(default=10000, ge=1000, le=100000)
    loss_fraction: float = Field(default=.2, ge=.05, le=.5)
    cooling_w_k: float = Field(default=50, ge=0, le=500)
    duration_s: float = Field(default=10, ge=5, le=60)

@app.get("/ml/metrics")
def ml_metrics():
    return trained()[1]

@app.post("/ml/predict")
def ml_predict(req: PredictionRequest):
    row = req.model_dump()
    motion = simulate(SimulationInput(planet=req.planet, mass_kg=req.mass_kg, thrust_newtons=req.thrust_newtons, initial_altitude_m=10, duration_s=req.duration_s, step_s=.5))
    heat = thermal(req.power_w, req.loss_fraction, 10000, req.cooling_w_k, 20, 20, req.duration_s)
    return {"source": "synthetic", "prediction": predict(row), "reference": {"net_acceleration_m_s2": motion["net_acceleration_m_s2"], "final_altitude_m": motion["points"][-1]["altitude_m"], "final_temperature_c": heat["final_temperature_c"]}}


from .analytics import analyze

@app.get("/analytics")
def analytics(planet: Literal["earth", "mars", "moon"] | None = None, landed: bool | None = None):
    return analyze(database.history(), planet, landed)


from .reports import csv_report, pdf_report

@app.get("/reports/{format}")
def report(format: Literal["pdf", "csv"], planet: Literal["earth", "mars", "moon"] | None = None, landed: bool | None = None):
    data = analyze(database.history(), planet, landed)
    content = pdf_report(data) if format == "pdf" else csv_report(data)
    return Response(content, media_type="application/pdf" if format == "pdf" else "text/csv", headers={"Content-Disposition": f"attachment; filename=gravitech-report.{format}"})
