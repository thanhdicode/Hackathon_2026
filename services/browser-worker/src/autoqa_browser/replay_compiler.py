"""Exploration-to-Playwright replay compiler.

Converts an AutonomousBrowserSession into a DeterministicReplaySpec.
The deterministic verifier replays the compiled flow independently
of the original browser agent.

The replay spec uses semantic locators (accessible role/name) where possible,
with fallback locators for resilience.
"""

from __future__ import annotations

from typing import Any

from pydantic import BaseModel, Field

from autoqa_shared.core import gen_id


class ReplayStep(BaseModel):
    step_id: str = Field(default_factory=lambda: gen_id("rstep"))
    action_type: str
    semantic_target: str = ""
    accessible_role: str = ""
    accessible_name: str = ""
    fallback_locator: str = ""
    input_value: str = ""
    input_value_source: str = "literal"
    expected_state: str = ""
    timeout_ms: int = 5000
    assertion: str = ""
    screenshot_checkpoint: bool = False


class DeterministicReplaySpec(BaseModel):
    spec_id: str = Field(default_factory=lambda: gen_id("replay"))
    run_id: str = ""
    base_url: str = ""
    steps: list[ReplayStep] = []
    viewport_width: int = 1280
    viewport_height: int = 720


class AutonomousBrowserSession(BaseModel):
    """Represents the output of an autonomous browser exploration session."""
    session_id: str = Field(default_factory=lambda: gen_id("session"))
    run_id: str = ""
    base_url: str = ""
    actions: list[dict[str, Any]] = []
    observations: list[dict[str, Any]] = []
    screenshots: list[str] = []
    final_url: str = ""
    success: bool = False
    stop_reason: str = ""


class ReplayCompiler:
    """Compiles autonomous browser sessions into deterministic replay specs."""

    def compile(
        self,
        session: AutonomousBrowserSession,
        viewport_width: int = 1280,
        viewport_height: int = 720,
    ) -> DeterministicReplaySpec:
        """Convert an autonomous session into a deterministic replay spec."""
        steps: list[ReplayStep] = []

        for action in session.actions:
            step = self._convert_action(action)
            if step is not None:
                steps.append(step)

        return DeterministicReplaySpec(
            run_id=session.run_id,
            base_url=session.base_url,
            steps=steps,
            viewport_width=viewport_width,
            viewport_height=viewport_height,
        )

    def _convert_action(self, action: dict[str, Any]) -> ReplayStep | None:
        """Convert a single autonomous action to a replay step."""
        action_type = action.get("action_type", action.get("type", "")).lower()

        if action_type == "navigate":
            return ReplayStep(
                action_type="goto",
                semantic_target=action.get("target", action.get("url", "")),
                fallback_locator=action.get("url", ""),
                expected_state="page loaded",
                screenshot_checkpoint=True,
            )
        elif action_type == "click":
            target = action.get("target", action.get("label", ""))
            role = action.get("role", "")
            name = action.get("accessible_name", target)
            testid = action.get("testid", "")
            fallback = action.get("selector", "")
            if testid:
                fallback = f'[data-testid="{testid}"]'
            elif not fallback and target:
                fallback = f'text="{target}"'

            return ReplayStep(
                action_type="click",
                semantic_target=target,
                accessible_role=role,
                accessible_name=name,
                fallback_locator=fallback,
                expected_state=action.get("expected_outcome", "visible feedback"),
                screenshot_checkpoint=True,
            )
        elif action_type in ("type", "input", "fill"):
            target = action.get("target", action.get("label", ""))
            value = action.get("value", "")
            testid = action.get("testid", "")
            fallback = action.get("selector", "")
            if testid:
                fallback = f'[data-testid="{testid}"]'
            elif not fallback and target:
                fallback = f'text="{target}"'

            return ReplayStep(
                action_type="fill",
                semantic_target=target,
                accessible_name=target,
                fallback_locator=fallback,
                input_value=value,
                input_value_source="literal",
                expected_state=action.get("expected_outcome", "input filled"),
            )
        elif action_type == "back":
            return ReplayStep(
                action_type="go_back",
                expected_state="previous page loaded",
            )
        elif action_type == "observe":
            return ReplayStep(
                action_type="wait",
                expected_state="page state stable",
                timeout_ms=1000,
            )
        elif action_type == "assert":
            return ReplayStep(
                action_type="assert",
                assertion=action.get("assertion", ""),
                expected_state=action.get("expected_outcome", ""),
            )
        else:
            return None

    def generate_playwright_code(self, spec: DeterministicReplaySpec) -> str:
        """Generate Playwright Python code from a replay spec."""
        lines: list[str] = [
            '"""Auto-generated deterministic replay script."""',
            "",
            "from playwright.sync_api import sync_playwright",
            "",
            "",
            "def run_replay(base_url: str) -> dict:",
            '    """Replay the autonomous journey deterministically."""',
            "    results = {}",
            "    with sync_playwright() as p:",
            f'        browser = p.chromium.launch(headless=True)',
            f'        context = browser.new_context(viewport={{"width": {spec.viewport_width}, "height": {spec.viewport_height}}})',
            "        page = context.new_page()",
            "",
        ]

        for i, step in enumerate(spec.steps):
            if step.action_type == "goto":
                url = step.semantic_target or step.fallback_locator
                if url and not url.startswith("http"):
                    url = f'{{base_url}}/{url.lstrip("/")}'
                lines.append(f'        page.goto({repr(url) if url else "base_url"}, wait_until="networkidle")')
            elif step.action_type == "click":
                locator = step.fallback_locator or f'text="{step.accessible_name}"'
                lines.append(f'        page.click({repr(locator)})')
                lines.append(f'        page.wait_for_timeout(300)')
            elif step.action_type == "fill":
                locator = step.fallback_locator or f'text="{step.accessible_name}"'
                lines.append(f'        page.fill({repr(locator)}, {repr(step.input_value)})')
            elif step.action_type == "go_back":
                lines.append(f'        page.go_back()')
            elif step.action_type == "wait":
                lines.append(f'        page.wait_for_timeout({step.timeout_ms})')
            elif step.action_type == "assert":
                lines.append(f'        # assert: {step.assertion}')

            if step.screenshot_checkpoint:
                lines.append(f'        page.screenshot(path="replay_step_{i}.png")')

        lines.extend([
            "",
            '        browser.close()',
            "        return results",
            "",
            "",
            'if __name__ == "__main__":',
            '    import sys',
            '    base = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:3111"',
            '    run_replay(base)',
        ])

        return "\n".join(lines)
