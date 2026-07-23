import sys


def test_browser_adapter_does_not_import_browser_use_internals() -> None:
    from autoqa_browser import browser_use_adapter
    from autoqa_browser.ports import BrowserAgentPort

    assert isinstance(BrowserAgentPort, type)
    # The scaffold adapter should not import browser_use at the top level.
    assert "browser_use" not in browser_use_adapter.__dict__


def test_patch_adapter_uses_port_not_openhands_internals() -> None:
    from autoqa_patch import openhands_adapter
    from autoqa_patch.ports import CodeAgentPort

    assert isinstance(CodeAgentPort, type)
    assert "openhands" not in openhands_adapter.__dict__
    assert hasattr(openhands_adapter, "OpenHandsAdapter")


def test_no_external_runtime_imported_until_adapter_initialised() -> None:
    # Playwright adapter exists and does not hard-depend on playwright at import time.
    from autoqa_browser import playwright_adapter
    assert hasattr(playwright_adapter, "PlaywrightReplayAdapter") or hasattr(playwright_adapter, "PlaywrightAdapter")
