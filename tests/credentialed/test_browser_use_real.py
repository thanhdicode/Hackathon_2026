"""Credentialed test: real browser-use execution.

Only runs when AUTOQA_LLM_API_KEY (or provider-specific key) is set.
Otherwise reports NOT_EXECUTED_MISSING_CREDENTIAL.
"""

from __future__ import annotations

import os
import pytest

from autoqa_browser.browser_use_adapter import BrowserUseAdapter, _check_credentials
from autoqa_browser.models import JourneyExecutionRequest


def _has_credentials() -> bool:
    ok, _ = _check_credentials()
    return ok


@pytest.mark.asyncio
async def test_browser_use_real_session():
    """Execute a real browser-use session against the demo app.

    This test requires:
    - AUTOQA_LLM_API_KEY or provider-specific key
    - browser-use installed in an isolated Python 3.12 environment
    - Demo app running on localhost:3111
    """
    if not _has_credentials():
        pytest.fail(
            "NOT_EXECUTED_MISSING_CREDENTIAL: "
            "Set AUTOQA_LLM_API_KEY (or GEMINI_API_KEY/OPENAI_API_KEY/ANTHROPIC_API_KEY) "
            "and install browser-use in a Python 3.12 venv to run this test."
        )

    request = JourneyExecutionRequest(
        run_id="credentialed-test",
        base_url=os.environ.get("AUTOQA_DEMO_URL", "http://localhost:3111"),
        persona_id="test-persona",
        journey_steps=[
            {"description": "Navigate to the home page"},
            {"description": "Add product p1 to cart"},
            {"description": "Add product p2 to cart"},
            {"description": "Go to checkout"},
            {"description": "Apply coupon SAVE10"},
            {"description": "Read the discount and total values"},
        ],
    )

    adapter = BrowserUseAdapter(headless=True)
    result = await adapter.execute_journey(request)

    # Must not be blocked by credential (since we checked above)
    assert result.stop_reason != "BLOCKED_BY_MODEL_CREDENTIAL"
    # Must have some observations
    assert len(result.observations) > 0 or len(result.errors) > 0
    # Must not be a fabricated success — either done or has real errors
    if result.success:
        assert result.stop_reason == "DONE"
    else:
        assert result.stop_reason in ("MAX_STEPS", "TIMEOUT", "EXECUTION_ERROR", "ORIGIN_VIOLATION")


@pytest.mark.asyncio
async def test_browser_use_records_execution_metadata():
    """Verify that browser-use adapter records execution metadata."""
    if not _has_credentials():
        pytest.fail(
            "NOT_EXECUTED_MISSING_CREDENTIAL: "
            "Set AUTOQA_LLM_API_KEY to run this test."
        )

    request = JourneyExecutionRequest(
        run_id="credentialed-meta-test",
        base_url=os.environ.get("AUTOQA_DEMO_URL", "http://localhost:3111"),
        persona_id="test-persona",
        journey_steps=[{"description": "Navigate to the home page"}],
    )

    adapter = BrowserUseAdapter(headless=True)
    result = await adapter.execute_journey(request)

    # The adapter should record duration
    assert result.duration_ms is not None or result.stop_reason in ("BLOCKED_BY_MODEL_CREDENTIAL", "IMPORT_ERROR")
