# GraviTech Suite — 1.0 release candidate

[Live demo](https://gravitech-suite.onrender.com/) · [API docs](https://gravitech-suite.onrender.com/docs)

Educational simulation and analytics platform. Not a validated antigravity device.

## Run locally (Python 3.12)

```bash
python -m pip install -r requirements.txt
python -m uvicorn backend.main:app --reload
python -m pytest -q
```

Dashboard: http://127.0.0.1:8000. API: /docs. Health: /health.

## Modules

- Vertical motion: a = F/m - g, constant force and gravity, no drag or orbit. Ground contact is approximated at discrete steps.
- Thermal: lumped heat capacity and linear cooling; electrical power is independent of thrust.
- Synthetic CSV: seeded simulated samples, not sensor measurements.
- Random Forest: 1000 training and 250 independent synthetic test samples; MAE, RMSE and R2 compare predictions to simulated references only.
- Three.js: schematic vertical animation, requires WebGL and CDN access.
- Analytics and PDF/CSV: latest 100 saved experiments, filtered by planet and ground contact.

## Deployment

Render Python web service, main branch, root directory empty. Build: pip install -r requirements.txt. Start: uvicorn backend.main:app --host 0.0.0.0 --port $PORT. Health endpoint: /health.

SQLite defaults to experiments.sqlite3; GRAVITECH_DB can point to a writable persistent disk when available. Free Render storage is ephemeral. Public demo records are shared; do not submit private information. No authentication or production-grade rate limiting is provided. First ML request may be slow on free compute.

## Release status

Release candidate pending browser checks and deployment verification. The original fictional concept is archived in frontend/index.html and not served by the API. No hardware validation is claimed.
