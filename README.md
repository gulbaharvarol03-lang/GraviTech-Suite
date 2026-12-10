# GraviTech Suite

**Experimental simulation & research analytics platform**

[Live demo](https://gravitech-suite.onrender.com/) | [API documentation](https://gravitech-suite.onrender.com/docs) | [Türkçe kılavuz](docs/USER_GUIDE_TR.md) | [English guide](docs/USER_GUIDE_EN.md)

[![CI](https://github.com/gulbaharvarol03-lang/GraviTech-Suite/actions/workflows/ci.yml/badge.svg)](https://github.com/gulbaharvarol03-lang/GraviTech-Suite/actions)

> Release candidate 1.0 · Educational software, not a validated antigravity technology.

## Overview
GraviTech Suite combines classical vertical-motion simulation, thermal modeling, reproducible synthetic datasets, machine-learning benchmarks, interactive 3D visualization and research reports in a bilingual dashboard.

## Architecture
```mermaid
flowchart TD
    UI[TR / EN Dashboard] --> API[FastAPI]
    API --> P[Motion and thermal models]
    API --> M[Synthetic data and Random Forest]
    API --> D[(SQLite)]
    D --> R[Analytics and PDF / CSV]
    P --> UI
```

## Features
| Module | Function |
| --- | --- |
| Motion | Earth, Mars and Moon; altitude, velocity and acceleration |
| Thermal | Energy, heat generation and temperature |
| 3D Lab | Schematic telemetry animation using Three.js |
| Data and AI | Seeded CSV generation; Random Forest regression |
| Analytics | Filter and compare the latest 100 motion experiments |
| Reports | English PDF and CSV exports |
| Localization | Turkish and English dashboard, saved language preference |

## Quick start
Python 3.12 recommended.
```bash
git clone https://github.com/gulbaharvarol03-lang/GraviTech-Suite.git
cd GraviTech-Suite
python -m pip install -r requirements.txt
python -m uvicorn backend.main:app --reload
```
Open http://127.0.0.1:8000. Run tests in a separate terminal: `python -m pytest -q`.

## API
| Method | Endpoint |
| --- | --- |
| GET | /health |
| POST | /simulate |
| POST | /thermal |
| POST | /batch.csv |
| GET | /ml/metrics |
| POST | /ml/predict |
| GET | /experiments |
| GET | /analytics |
| GET | /reports/pdf or /reports/csv |

Interactive schemas: /docs.

## Scientific scope
Motion uses a = F/m − g with constant upward force and gravity; no drag or orbital dynamics. Ground contact is approximated at discrete time steps. Thermal modeling uses lumped heat capacity and linear cooling; power is independent of thrust. Random Forest uses 1000 synthetic training and 250 synthetic test samples with separate seeds. MAE, RMSE and R² measure agreement with simulated references only.

## Deployment and data
Render Python service, main branch, empty root directory. Build: `pip install -r requirements.txt`. Start: `uvicorn backend.main:app --host 0.0.0.0 --port $PORT`. Health path: /health.
SQLite defaults to experiments.sqlite3; set GRAVITECH_DB to a writable persistent path if available. Free hosting has ephemeral storage and limited compute. Public records are shared; do not submit confidential data. Authentication and production-grade rate limiting are not provided.

## Project structure
- backend/ — API, physics, thermal, ML, database and reports
- frontend/ — dashboard, logo and archived original concept
- tests/ — automated Python tests
- docs/ — bilingual user guides
- .github/workflows/ — continuous integration

## Release status
Release candidate: browser and latest deployment checks pending. The original fictional concept is archived and not publicly served by the application. No hardware validation is claimed. Source is publicly visible; no reuse license is asserted here.
