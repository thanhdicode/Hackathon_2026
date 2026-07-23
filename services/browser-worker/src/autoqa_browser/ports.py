"""Port interfaces for the browser worker.

These are the stable contracts that adapters must implement.
browser-use and Playwright are wrapped behind these interfaces.
"""

from __future__ import annotations

from typing import Protocol, runtime_checkable

from autoqa_browser.models import JourneyExecutionRequest, JourneyExecutionResult


@runtime_checkable
class BrowserAgentPort(Protocol):
    """Port for browser agent execution.

    browser-use is the primary exploratory browser agent.
    Playwright is the deterministic replay engine.
    Stagehand is optional and stays behind the same interface.
    """

    async def execute_journey(
        self,
        request: JourneyExecutionRequest,
    ) -> JourneyExecutionResult:
        """Execute a persona journey and return observations + evidence."""
        ...
