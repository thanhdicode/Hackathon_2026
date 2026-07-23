"""Playwright adapter for deterministic replay.

Playwright is the deterministic browser and regression engine.
Used for reproduction and verification, not exploration.
"""

from __future__ import annotations

from autoqa_browser.models import JourneyExecutionRequest, JourneyExecutionResult


class PlaywrightAdapter:
    """Adapter for Playwright deterministic browser automation.

    Used for:
    - Deterministic reproduction of observed bugs.
    - Regression replay after patching.
    - Verification replay in the independent verifier.
    """

    def __init__(self, headless: bool = True):
        self._headless = headless

    async def execute_journey(
        self,
        request: JourneyExecutionRequest,
    ) -> JourneyExecutionResult:
        """Execute a deterministic journey using Playwright.

        In this scaffold phase, returns a placeholder result.
        """
        return JourneyExecutionResult(
            run_id=request.run_id,
            success=False,
            errors=["playwright_adapter: not yet implemented in scaffold phase"],
            final_url=request.base_url,
            stop_reason="SCAFFOLD_NOT_IMPLEMENTED",
        )

    async def replay(
        self,
        script_path: str,
        base_url: str,
    ) -> JourneyExecutionResult:
        """Replay a recorded script deterministically.

        Used by the Reproduction Agent and the Independent Verifier.
        """
        return JourneyExecutionResult(
            run_id="replay",
            success=False,
            errors=["playwright_adapter.replay: not yet implemented in scaffold phase"],
            final_url=base_url,
            stop_reason="SCAFFOLD_NOT_IMPLEMENTED",
        )
