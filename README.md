# Ops Playground

Simple FastAPI prototype for local DevOps practice.

## What This Repo Includes

- FastAPI app served from `main.py`
- Dashboard UI at `/`
- Health probe at `/healthz`
- Readiness probe at `/readyz`
- JSON status endpoint at `/api/status`
- JSON deployment history endpoint at `/api/deployments`
- Static assets in `static/`
- Jinja templates in `templates/`
- `uv`-managed local environment in `.venv`
- GitHub Actions CI workflow with separate `test` and `build` jobs

## Tech Stack

- Python 3.12
- FastAPI
- Jinja2
- Uvicorn
- uv
- GitHub Actions

## Project Layout

```text
.
├── .github/workflows/ci.yml
├── main.py
├── pyproject.toml
├── uv.lock
├── static/
│   └── css/site.css
└── templates/
    ├── base.html
    └── index.html
```

## Local Setup

From the project root:

```bash
uv sync
```

This creates or updates the local `.venv` and installs the locked dependencies from `uv.lock`.

If you are using an IDE like PyCharm, point the interpreter to:

```text
.venv/bin/python
```

## Run Locally

Start the development server:

```bash
uv run uvicorn main:app --reload
```

Then open:

- <http://127.0.0.1:8000/>
- <http://127.0.0.1:8000/healthz>
- <http://127.0.0.1:8000/readyz>
- <http://127.0.0.1:8000/api/status>
- <http://127.0.0.1:8000/api/deployments>
- <http://127.0.0.1:8000/docs>

Stop the server with `Ctrl+C`.

## GitHub Actions CI

This repo includes a workflow at `.github/workflows/ci.yml`.

It runs on:

- pushes to `main`
- pull requests targeting `main`
- manual runs with `workflow_dispatch`

### Test Job

The `test` job:

- checks out the repo
- sets up Python using `.python-version`
- installs `uv`
- runs `uv sync --locked`
- runs a smoke test with:

```bash
uv run python -c "import main; print(main.app.title)"
```

### Build Job

The `build` job:

- waits for the `test` job to pass
- creates `devops-practice.tar.gz`
- uploads it as a GitHub Actions artifact named `devops-practice-build`

## Notes

- This is a starter prototype intended for DevOps practice.
- The current CI test is a smoke test, not a full `pytest` suite.
- The current build step produces a tarball artifact, not a Docker image.
