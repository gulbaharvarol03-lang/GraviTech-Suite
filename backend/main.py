"""Local FastAPI service for reproducible experimental simulations."""
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from .physics_engine import SimulationInput, simulate

app = FastAPI(title="GraviTech Simulation API", version="0.1.0")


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
        return simulate(SimulationInput(**req.model_dump()))
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
