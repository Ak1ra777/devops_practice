## Ops Playground

Simple FastAPI prototype for local DevOps practice.

### What it includes

- HTML dashboard at `/`
- Health endpoint at `/healthz`
- Readiness endpoint at `/readyz`
- JSON status feed at `/api/status`
- JSON deployment history at `/api/deployments`

### Environment

This repo is configured to use a local `uv` project environment in `.venv`.

### Run

```bash
uv sync
uv run uvicorn main:app --reload
```

Then open <http://127.0.0.1:8000>.
