"""Minimum control-plane API for the hero demo.

Endpoints:
    POST /api/runs          — Start a new run
    GET  /api/runs/{run_id} — Get run status
    GET  /api/runs/{run_id}/events — Get state transitions
    GET  /api/runs/{run_id}/artifacts — Get artifact listing

No authentication, billing, or multi-tenancy in this phase.
"""

from __future__ import annotations

import asyncio
import json
from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from autoqa_orchestrator.hero_demo import HeroDemoOrchestrator


app = FastAPI(
    title="AutoQA Control Plane",
    description="Minimum API for the hero demo vertical slice",
    version="0.1.0",
)


class StartRunRequest(BaseModel):
    repository_path: str = Field(default="fixtures/demo-app")
    application_url: str | None = None
    start_command: str | None = None
    journey_id: str = "hero-checkout-save10"
    approve_patch: bool = False


class StartRunResponse(BaseModel):
    run_id: str
    status: str
    message: str


class RunStatus(BaseModel):
    run_id: str
    status: str
    bug_detected: bool = False
    reproduction_confirmed: bool = False
    top_candidate_file: str = ""
    patch_applied: bool = False
    build_passed: bool = False
    browser_retest_passed: bool = False
    acceptance_gate_passed: bool = False
    before_values: dict[str, int] = {}
    after_values: dict[str, int] = {}
    errors: list[str] = []


# In-memory store for demo
_runs: dict[str, dict[str, Any]] = {}


@app.post("/api/runs", response_model=StartRunResponse)
async def start_run(req: StartRunRequest) -> StartRunResponse:
    """Start a new hero demo run."""
    orchestrator = HeroDemoOrchestrator(
        approve_patch=req.approve_patch,
        approve_local_apply=req.approve_patch,
    )
    run_id = orchestrator.run_id
    _runs[run_id] = {"status": "RUNNING", "result": None}

    async def _run() -> None:
        result = await orchestrator.run()
        _runs[run_id] = {
            "status": result.status,
            "result": result,
        }

    asyncio.create_task(_run())

    return StartRunResponse(
        run_id=run_id,
        status="RUNNING",
        message="Run started. Poll GET /api/runs/{run_id} for status.",
    )


@app.get("/api/runs/{run_id}", response_model=RunStatus)
async def get_run(run_id: str) -> RunStatus:
    """Get run status."""
    entry = _runs.get(run_id)
    if entry is None:
        raise HTTPException(status_code=404, detail="Run not found")
    if entry["result"] is None:
        return RunStatus(run_id=run_id, status="RUNNING")
    r = entry["result"]
    return RunStatus(
        run_id=r.run_id,
        status=r.status,
        bug_detected=r.bug_detected,
        reproduction_confirmed=r.reproduction_confirmed,
        top_candidate_file=r.top_candidate_file,
        patch_applied=r.patch_applied,
        build_passed=r.build_passed,
        browser_retest_passed=r.browser_retest_passed,
        acceptance_gate_passed=r.acceptance_gate_passed,
        before_values=r.before_values,
        after_values=r.after_values,
        errors=r.errors,
    )


@app.get("/api/runs/{run_id}/events")
async def get_run_events(run_id: str) -> dict[str, Any]:
    """Get state transition events for a run."""
    entry = _runs.get(run_id)
    if entry is None:
        raise HTTPException(status_code=404, detail="Run not found")
    if entry["result"] is None:
        return {"run_id": run_id, "events": []}
    return {
        "run_id": run_id,
        "events": entry["result"].state_transitions,
    }


@app.get("/api/runs/{run_id}/artifacts")
async def get_run_artifacts(run_id: str) -> dict[str, Any]:
    """Get artifact listing for a run."""
    artifacts_root = Path("artifacts") / "runs" / run_id
    if not artifacts_root.exists():
        raise HTTPException(status_code=404, detail="Artifacts not found")

    artifacts: list[dict[str, Any]] = []
    for f in artifacts_root.rglob("*"):
        if f.is_file():
            artifacts.append(
                {
                    "path": str(f.relative_to(artifacts_root)),
                    "size": f.stat().st_size,
                }
            )
    return {"run_id": run_id, "artifacts": artifacts}
