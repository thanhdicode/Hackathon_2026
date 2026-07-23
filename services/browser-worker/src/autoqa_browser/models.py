"""Browser worker models."""

from __future__ import annotations

from typing import Any
from uuid import uuid4

from pydantic import BaseModel, Field


class JourneyExecutionRequest(BaseModel):
    """Request to execute a browser journey."""

    request_id: str = Field(default_factory=lambda: str(uuid4()))
    run_id: str
    base_url: str
    persona_id: str
    journey_steps: list[dict[str, Any]] = Field(default_factory=list)
    viewport: str = "1280x720"
    auth_scope: str | None = None
    max_duration_seconds: int = 300


class JourneyExecutionResult(BaseModel):
    """Result of a browser journey execution."""

    result_id: str = Field(default_factory=lambda: str(uuid4()))
    run_id: str
    success: bool = False
    observations: list[dict[str, Any]] = Field(default_factory=list)
    screenshots: list[str] = Field(default_factory=list)
    dom_snapshots: list[str] = Field(default_factory=list)
    console_messages: list[dict[str, Any]] = Field(default_factory=list)
    network_requests: list[dict[str, Any]] = Field(default_factory=list)
    accessibility_snapshots: list[dict[str, Any]] = Field(default_factory=list)
    errors: list[str] = Field(default_factory=list)
    duration_ms: int = 0
    final_url: str = ""
    stop_reason: str | None = None
