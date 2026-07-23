"""browser-use adapter.

Wraps browser-use as a pinned Python dependency behind the BrowserAgentPort.
Does not import internal/private modules unless documented in an ADR.
"""

from __future__ import annotations

from autoqa_browser.models import JourneyExecutionRequest, JourneyExecutionResult


class BrowserUseAdapter:
    """Adapter for browser-use exploratory browser agent.

    browser-use is installed as a pinned Python dependency.
    This adapter wraps it behind the AutoQA BrowserAgentPort interface.
    """

    def __init__(self, headless: bool = True):
        self._headless = headless
        self._agent = None  # Lazy-initialized; actual browser-use Agent created on demand

    async def execute_journey(
        self,
        request: JourneyExecutionRequest,
    ) -> JourneyExecutionResult:
        """Execute a journey using browser-use.

        In this scaffold phase, returns a placeholder result.
        The real implementation will create a browser-use Agent and run the journey.
        """
        # Scaffold: actual browser-use integration deferred to vertical slice.
        # Do not import browser-use internals here.
        return JourneyExecutionResult(
            run_id=request.run_id,
            success=False,
            errors=["browser_use_adapter: not yet implemented in scaffold phase"],
            final_url=request.base_url,
            stop_reason="SCAFFOLD_NOT_IMPLEMENTED",
        )
