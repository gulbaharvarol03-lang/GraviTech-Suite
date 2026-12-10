# GraviTech Suite

Experimental propulsion simulation and analytics prototype. Educational hypothetical model; no validated antigravity claims.

## Run locally

```bash
python -m pip install -r requirements.txt
python -m uvicorn backend.main:app --reload
```

Open http://127.0.0.1:8000 for the dashboard, /docs for API documentation and /legacy for the original fictional concept (its AI metrics are illustrative, not measured). Experiments are stored locally in SQLite; the latest 100 summaries appear in the dashboard. The model assumes constant upward force and gravity, vertical motion only, no atmosphere or orbital dynamics. Ground contact is approximated at discrete time steps.

Run tests: `python -m pytest -q`.
