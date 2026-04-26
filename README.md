# Ops Playground - CI/CD Pipeline Assignment

Simple FastAPI web application created for **DevOps Assignment 1: CI/CD Pipeline Automation & Deployment Strategies**.

The goal of this project is to demonstrate a complete CI/CD workflow where automated tests run before deployment, and production deployment happens only after the CI stage succeeds.

## Live Application

Live URL: https://devops-practice-kiu.vercel.app/

## Screenshots

### Hosted Application

![Hosted Application](hosted_application.png)

### Successful GitHub Actions Run

![Successful GitHub Actions Run](actions-runs.png)

### CI Tests Passed

![CI Tests Passed](ci-tests-success.png)

### Vercel Deployment Passed

![Vercel Deployment Passed](cd-vercel-success.png)

## What This Repo Includes

- FastAPI app served from `main.py`
- Dashboard UI at `/`
- Health probe at `/healthz`
- Readiness probe at `/readyz`
- JSON status endpoint at `/api/status`
- JSON deployment history endpoint at `/api/deployments`
- Jinja templates in `templates/`
- Static assets in `static/`
- Automated tests in `tests/test_app.py`
- GitHub Actions CI/CD workflow in `.github/workflows/main.yml`
- Vercel deployment configuration in `vercel.json`

## Tech Stack

- Python 3.12
- FastAPI
- Jinja2
- Uvicorn
- uv
- Pytest
- GitHub Actions
- Vercel

## Project Layout

```text
.
├── .github/
│   └── workflows/
│       └── main.yml
├── main.py
├── pyproject.toml
├── uv.lock
├── vercel.json
├── tests/
│   └── test_app.py
├── static/
│   └── css/
│       └── site.css
└── templates/
    ├── base.html
    └── index.html
```

## Local Setup

Install all project dependencies, including test dependencies:

```bash
uv sync --all-groups
```

Run the application locally:

```bash
uv run uvicorn main:app --reload
```

Then open:

- http://127.0.0.1:8000/
- http://127.0.0.1:8000/healthz
- http://127.0.0.1:8000/readyz
- http://127.0.0.1:8000/api/status
- http://127.0.0.1:8000/api/deployments

## Running Tests Locally

Run the automated test suite:

```bash
uv run pytest
```

Run the lightweight Python compile check:

```bash
uv run python -m compileall main.py
```

The test suite checks that:

- The homepage renders successfully.
- The homepage contains expected page content.
- The `/healthz` endpoint returns a valid status response.

## CI/CD Pipeline Description

The CI/CD pipeline is implemented with GitHub Actions.

Workflow file:

```text
.github/workflows/main.yml
```

The workflow runs on:

- Every push
- Every pull request

The pipeline has two jobs:

1. **CI Tests**
2. **CD - Vercel**

### 1. CI Tests

The CI job is responsible for validating the application before deployment.

It performs the following steps:

1. Checks out the repository.
2. Installs `uv`.
3. Sets up Python 3.12.
4. Installs dependencies using:

```bash
uv sync --all-groups
```

5. Runs automated tests using:

```bash
uv run pytest
```

6. Runs a lightweight compile check using:

```bash
uv run python -m compileall main.py
```

If any test fails, the CI job fails and the deployment job does not run.

### 2. CD - Vercel

The deployment job is responsible for publishing the application to Vercel.

It performs the following steps:

1. Waits for the CI job to pass.
2. Runs only on pushes to the `main` branch.
3. Installs `uv` and Python 3.12.
4. Installs the Vercel CLI.
5. Pulls the Vercel project environment.
6. Builds the project for production.
7. Deploys the prebuilt output to Vercel production.

The deployment job depends on the CI job using:

```yaml
needs: test
```

This guarantees that deployment only happens after automated tests pass.

The deployment job is also restricted to the `main` branch using:

```yaml
if: github.event_name == 'push' && github.ref == 'refs/heads/main'
```

This means pull requests and feature branch pushes run tests, but they do not deploy to production.

## Deployment Strategy

The chosen update strategy is **Recreate / Atomic Deployment using Vercel**.

For this project, the live production application is replaced only after the GitHub Actions CI stage succeeds. This is appropriate for a small FastAPI web application because the deployment process is simple, fast, and low-risk.

Automatic Vercel Git deployments are disabled in `vercel.json`:

```json
{
  "git": {
    "deploymentEnabled": false
  }
}
```

This ensures that Vercel does not deploy directly from GitHub before tests pass. Instead, GitHub Actions controls the full deployment flow:

```text
Code push
    ↓
Install dependencies
    ↓
Run automated tests
    ↓
Run compile check
    ↓
Deploy to Vercel only if CI succeeds
```

This strategy reduces release risk because broken code is blocked during the CI stage and cannot reach production through the pipeline.

## Rollback Guide

If a bug is discovered in production, the application can be reverted to a previous stable deployment.

### Rollback using Vercel Dashboard

1. Open the Vercel dashboard.
2. Select this project.
3. Go to the **Deployments** tab.
4. Find the previous stable production deployment.
5. Restore, promote, or rollback to that deployment.
6. Open the live application URL and verify that the previous stable version is active.

### Rollback using Git

If the bug came from a bad Git commit, revert it:

```bash
git revert <bad_commit_hash>
git push origin main
```

After pushing to `main`, GitHub Actions will run again. If the tests pass, the corrected version will be deployed to Vercel.

### Rollback using Vercel CLI

A rollback can also be triggered with the Vercel CLI:

```bash
vercel rollback
```

## Required GitHub Secrets

The deployment workflow uses the following GitHub Actions secrets:

```text
VERCEL_TOKEN
VERCEL_ORG_ID
VERCEL_PROJECT_ID
```

These are configured in:

```text
GitHub Repository → Settings → Secrets and variables → Actions
```

## Assignment Requirements Satisfied

- The application source code is hosted in a GitHub repository.
- The repository includes a Pytest testing suite.
- GitHub Actions installs dependencies and runs tests automatically.
- The workflow runs on pushes and pull requests.
- Deployment is blocked if tests fail.
- The application is hosted on Vercel free tier.
- Production deployment is triggered from the CI/CD pipeline only after tests pass.
- The chosen deployment strategy is documented.
- The rollback protocol is documented.
- The README includes the live application link and screenshots.