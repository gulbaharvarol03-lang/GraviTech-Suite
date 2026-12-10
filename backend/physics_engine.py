"""One-dimensional hypothetical propulsion model.

This is an educational *toy model*, not an experimentally validated
antigravity mechanism. Input thrust is an assumed external force in newtons.
"""
from dataclasses import asdict, dataclass
from math import isfinite

GRAVITY = {"earth": 9.81, "mars": 3.71, "moon": 1.62}


@dataclass(frozen=True)
class SimulationInput:
    planet: str = "earth"
    mass_kg: float = 100.0
    thrust_newtons: float = 981.0
    initial_velocity_m_s: float = 0.0
    initial_altitude_m: float = 0.0
    duration_s: float = 10.0
    step_s: float = 0.1


@dataclass(frozen=True)
class SimulationPoint:
    time_s: float
    altitude_m: float
    velocity_m_s: float
    acceleration_m_s2: float


def simulate(config: SimulationInput) -> dict:
    if config.planet not in GRAVITY:
        raise ValueError("planet must be one of: earth, mars, moon")
    vals = (config.mass_kg, config.thrust_newtons, config.initial_velocity_m_s,
            config.initial_altitude_m, config.duration_s, config.step_s)
    if not all(isfinite(x) for x in vals):
        raise ValueError("all numeric inputs must be finite")
    if config.mass_kg <= 0 or config.step_s <= 0 or config.duration_s <= 0:
        raise ValueError("mass, step and duration must be positive")
    if config.duration_s > 3600 or config.step_s < 0.001 or config.duration_s / config.step_s > 100000:
        raise ValueError("simulation length is outside safety bounds")
    if config.initial_altitude_m < 0 or config.thrust_newtons < 0:
        raise ValueError("altitude and thrust cannot be negative")

    g = GRAVITY[config.planet]
    acceleration = config.thrust_newtons / config.mass_kg - g
    altitude = config.initial_altitude_m
    velocity = config.initial_velocity_m_s
    time = 0.0
    points = [SimulationPoint(time, altitude, velocity, acceleration)]
    landed = False
    # Exact constant-acceleration integration, with a shorter final step.
    while time < config.duration_s - 1e-10:
        dt = min(config.step_s, config.duration_s - time)
        next_altitude = altitude + velocity * dt + 0.5 * acceleration * dt * dt
        next_velocity = velocity + acceleration * dt
        time = min(config.duration_s, time + dt)
        if next_altitude < 0:
            altitude = 0.0
            velocity = 0.0
            landed = True
            points.append(SimulationPoint(round(time, 9), altitude, velocity, acceleration))
            break
        altitude, velocity = next_altitude, next_velocity
        points.append(SimulationPoint(round(time, 9), altitude, velocity, acceleration))
    return {
        "model": "hypothetical_constant_thrust_1d_v1",
        "validated_physics": False,
        "planet": config.planet,
        "gravity_m_s2": g,
        "net_acceleration_m_s2": acceleration,
        "landed": landed,
        "points": [asdict(p) for p in points],
    }
