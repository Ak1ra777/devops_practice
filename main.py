from __future__ import annotations

from datetime import UTC, datetime
from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles


BASE_DIR = Path(__file__).resolve().parent
STARTED_AT = datetime.now(UTC)

SERVICES = [
    {
        "name": "edge-gateway",
        "status": "Healthy",
        "version": "v1.14.2",
        "uptime": "99.98%",
        "latency": "41 ms",
        "notes": "Routing ingress traffic for the staging stack.",
    },
    {
        "name": "auth-api",
        "status": "Healthy",
        "version": "v2.3.0",
        "uptime": "99.95%",
        "latency": "58 ms",
        "notes": "Handles login, tokens, and service authentication.",
    },
    {
        "name": "worker-pool",
        "status": "Scaling",
        "version": "v0.9.7",
        "uptime": "99.71%",
        "latency": "73 ms",
        "notes": "Background jobs are ramping up after a fresh deploy.",
    },
    {
        "name": "postgres-primary",
        "status": "Healthy",
        "version": "15.8",
        "uptime": "100%",
        "latency": "12 ms",
        "notes": "Primary transactional database with nightly backups.",
    },
]

PIPELINE_STAGES = [
    {"name": "Build", "state": "Passed", "detail": "Container image assembled in 1m 42s."},
    {"name": "Test", "state": "Passed", "detail": "Smoke tests and API checks are green."},
    {"name": "Scan", "state": "Passed", "detail": "No critical CVEs in the current release."},
    {"name": "Deploy", "state": "Running", "detail": "Rolling update is moving through staging."},
]

DEPLOYMENTS = [
    {
        "version": "2026.04.18-1",
        "environment": "staging",
        "status": "Rolling out",
        "owner": "akira",
        "time": "3 minutes ago",
    },
    {
        "version": "2026.04.17-4",
        "environment": "production",
        "status": "Completed",
        "owner": "release-bot",
        "time": "18 hours ago",
    },
    {
        "version": "2026.04.16-3",
        "environment": "staging",
        "status": "Completed",
        "owner": "release-bot",
        "time": "2 days ago",
    },
]

RUNBOOK = [
    "Hit /healthz from your load balancer or uptime checker.",
    "Use /readyz as the readiness probe endpoint for container orchestration.",
    "Use /api/status and /api/deployments for CLI checks or test automation.",
    "Swap the sample service data with real metrics once your pipeline is ready.",
]


def utc_now() -> datetime:
    return datetime.now(UTC)


app = FastAPI(
    title="Ops Playground",
    summary="A simple FastAPI prototype for DevOps practice.",
    version="0.1.0",
)
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))


@app.get("/")
async def homepage(request: Request):
    healthy_services = sum(service["status"] == "Healthy" for service in SERVICES)
    context = {
        "request": request,
        "services": SERVICES,
        "pipeline_stages": PIPELINE_STAGES,
        "deployments": DEPLOYMENTS,
        "runbook": RUNBOOK,
        "healthy_services": healthy_services,
        "total_services": len(SERVICES),
        "timestamp": utc_now().strftime("%Y-%m-%d %H:%M:%S UTC"),
        "uptime_seconds": int((utc_now() - STARTED_AT).total_seconds()),
    }
    return templates.TemplateResponse(request=request, name="index.html", context=context)


@app.get("/healthz")
async def healthz():
    return {
        "status": "ok",
        "service": app.title,
        "started_at": STARTED_AT.isoformat(),
        "timestamp": utc_now().isoformat(),
        "uptime_seconds": int((utc_now() - STARTED_AT).total_seconds()),
    }


@app.get("/readyz")
async def readyz():
    healthy_services = sum(service["status"] == "Healthy" for service in SERVICES)
    return {
        "status": "ready",
        "healthy_services": healthy_services,
        "total_services": len(SERVICES),
        "timestamp": utc_now().isoformat(),
    }


@app.get("/api/status")
async def api_status():
    return {
        "environment": "staging",
        "timestamp": utc_now().isoformat(),
        "services": SERVICES,
        "pipeline": PIPELINE_STAGES,
    }


@app.get("/api/deployments")
async def api_deployments():
    return {
        "items": DEPLOYMENTS,
        "count": len(DEPLOYMENTS),
        "generated_at": utc_now().isoformat(),
    }
