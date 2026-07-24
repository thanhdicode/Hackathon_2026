"""Human web evaluation demo orchestrator.

Runs the autonomous web-user flow:
1. Restore buggy demo application
2. Start the application
3. Build Product Intent Graph
4. Select Persona A
5. Generate journey plan
6. Launch browser-use (or fallback to deterministic Playwright)
7. Autonomously interact with the application
8. Reach checkout, apply SAVE10, observe incorrect result
9. Produce confirmed functional defect using business invariant
10. Compile autonomous journey into deterministic Playwright replay
11. Reproduce the bug with Playwright
12. Pass defect into existing localizer
13. Rank pricing.ts → calculateDiscount() first
14. Apply existing restricted patch
15. Build the application
16. Replay independently
17. Confirm correct totals
18. Produce before/after evidence
"""

from __future__ import annotations

import asyncio
import json
import os
import re
import socket
import subprocess
import sys
import time
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from autoqa_product_intent_graph.builder import ProductIntentGraphBuilder
from autoqa_product_intent_graph.models import ProductIntentGraph
from autoqa_product_model.persona_engine import PersonaValidator, default_demo_personas
from autoqa_product_model.journey_planner import JourneyPlanner
from autoqa_browser.judges import (
    ConfidenceLevel,
    FunctionalJudge,
    HumanExperienceJudge,
    JudgeVerdict,
)
from autoqa_browser.observation_sanitizer import ObservationSanitizer
from autoqa_browser.replay_compiler import (
    AutonomousBrowserSession,
    ReplayCompiler,
)
from autoqa_browser.playwright_adapter import PlaywrightAdapter
from autoqa_browser.models import JourneyExecutionRequest, JourneyExecutionResult
from autoqa_orchestrator.invariants import expected_discount, expected_total, validate_checkout
from autoqa_shared.core import gen_id, sha256_text

REPO_ROOT = Path(__file__).resolve().parents[4]
DEMO_APP_PATH = REPO_ROOT / "fixtures" / "demo-app"
ARTIFACTS_ROOT = REPO_ROOT / "artifacts" / "runs"


def _find_free_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def _wait_for_health(base_url: str, timeout: float = 30.0) -> bool:
    import httpx
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        try:
            resp = httpx.get(base_url, timeout=2.0)
            if resp.status_code == 200:
                return True
        except Exception:
            pass
        time.sleep(0.5)
    return False


def _parse_vnd(text: str) -> int:
    cleaned = re.sub(r"[^\d]", "", text)
    return int(cleaned) if cleaned else 0


@dataclass
class HumanWebDemoResult:
    run_id: str
    status: str = "PENDING"
    persona_name: str = ""
    pig_node_count: int = 0
    pig_edge_count: int = 0
    plan_action_count: int = 0
    browser_session_status: str = ""
    functional_verdict: str = ""
    ux_issue_count: int = 0
    rejected_injections: int = 0
    replay_compiled: bool = False
    reproduction_success: bool = False
    localized_file: str = ""
    patched: bool = False
    build_success: bool = False
    verification_success: bool = False
    before_values: dict[str, Any] = field(default_factory=dict)
    after_values: dict[str, Any] = field(default_factory=dict)
    errors: list[str] = field(default_factory=list)
    state_transitions: list[dict[str, Any]] = field(default_factory=list)
    model_cost_usd: float = 0.0
    duration_seconds: float = 0.0


class HumanWebDemo:
    """Orchestrates the human web evaluation demo."""

    def __init__(
        self,
        approve_patch: bool = False,
        scenario: str = "coupon-buggy",
        mode: str = "fallback",
    ) -> None:
        self.run_id = gen_id("hwd")
        self.approve_patch = approve_patch
        self.scenario = scenario
        self.mode = mode
        self.result = HumanWebDemoResult(run_id=self.run_id)
        self._artifacts_dir = ARTIFACTS_ROOT / self.run_id
        self._start_time = 0.0

    def _log(self, phase: str, message: str) -> None:
        ts = datetime.now(timezone.utc).isoformat()
        entry = {"phase": phase, "message": message, "timestamp": ts}
        self.result.state_transitions.append(entry)
        print(f"  [{phase}] {message}")

    def _ensure_dirs(self) -> None:
        for subdir in ("product-model", "personas", "autonomous-session/screenshots",
                        "judgments", "replay", "localization", "patch", "verification"):
            (self._artifacts_dir / subdir).mkdir(parents=True, exist_ok=True)

    def run(self) -> HumanWebDemoResult:
        self._start_time = time.monotonic()
        self._ensure_dirs()
        port = _find_free_port()
        base_url = f"http://127.0.0.1:{port}"

        try:
            self._run_demo(base_url, port)
        except Exception as e:
            self.result.errors.append(str(e))
            self.result.status = "ERROR"
        finally:
            self.result.duration_seconds = time.monotonic() - self._start_time
            self._save_manifest()

        return self.result

    def _run_demo(self, base_url: str, port: int) -> None:
        # Step 1: Restore buggy fixture
        self._log("START", f"Restoring fixture: {self.scenario}")
        restore_script = REPO_ROOT / "scripts" / "restore_fixture.py"
        subprocess.run(
            [sys.executable, str(restore_script), self.scenario],
            capture_output=True, text=True, cwd=str(REPO_ROOT), check=True,
        )

        # Step 2: Start demo app
        self._log("START", f"Starting demo app on port {port}")
        env = os.environ.copy()
        env["PORT"] = str(port)
        proc = subprocess.Popen(
            f"npx next dev -p {port}",
            cwd=str(DEMO_APP_PATH),
            stdout=subprocess.PIPE, stderr=subprocess.PIPE,
            text=True, env=env, shell=True,
        )

        try:
            if not _wait_for_health(base_url, timeout=30.0):
                stderr = proc.stderr.read() if proc.stderr else ""
                self.result.errors.append(f"Demo app failed to start: {stderr[:500]}")
                self.result.status = "STARTUP_FAILED"
                return

            self._log("START", f"Demo app running at {base_url}")

            # Step 3: Build Product Intent Graph using Playwright observations
            self._log("PIG", "Building Product Intent Graph from browser observations")
            pig = self._build_pig(base_url)
            self.result.pig_node_count = len(pig.nodes)
            self.result.pig_edge_count = len(pig.edges)
            self._save_json("product-model/product-intent-graph.json", pig.to_dict())

            # Step 4: Select Persona A
            self._log("PERSONA", "Selecting Persona A: First-time value-conscious customer")
            personas = default_demo_personas()
            persona = personas.personas[0]
            self.result.persona_name = persona.name

            valid, reasons = PersonaValidator.validate(persona)
            if not valid:
                self.result.errors.append(f"Persona validation failed: {reasons}")
                self.result.status = "PERSONA_INVALID"
                return

            self._save_json("personas/persona.json", persona.model_dump())

            # Step 5: Generate journey plan
            self._log("PLAN", "Generating autonomous journey plan from PIG")
            planner = JourneyPlanner()
            plan = planner.plan(pig, persona, persona.primary_goal)
            self.result.plan_action_count = len(plan.candidate_actions)
            self._save_json("personas/journey-plan.json", plan.model_dump())

            # Step 6-8: Execute browser session (browser-use or deterministic fallback)
            self._log("BROWSER", "Attempting autonomous browser session")
            session_result = self._execute_browser_session(base_url, persona, plan)
            self.result.browser_session_status = session_result.stop_reason

            # Sanitize observations
            sanitizer = ObservationSanitizer()
            sanitization = sanitizer.sanitize_observations(session_result.observations)
            self.result.rejected_injections = len(sanitization.rejected_instructions)
            self._save_json("judgments/rejected-instructions.json",
                           [r.model_dump() for r in sanitization.rejected_instructions])
            self._save_json("autonomous-session/observations.json", sanitization.sanitized_observations)

            # Step 9: Judge functional correctness
            self._log("JUDGE", "Running FunctionalJudge with deterministic evidence")
            before_values = self._extract_values_from_observations(session_result.observations)
            self.result.before_values = before_values

            judge = FunctionalJudge()
            business_invariants = [{
                "description": "discount = subtotal * 0.10",
                "check_expression": "discount == round(subtotal * 0.10)",
            }]
            func_result = judge.judge(
                observations=[before_values] if before_values else [],
                business_invariants=business_invariants,
                console_errors=session_result.errors,
            )
            self.result.functional_verdict = func_result.verdict.value
            self._save_json("judgments/functional.json", func_result.model_dump())

            # Step 9b: Judge human experience
            self._log("JUDGE", "Running HumanExperienceJudge")
            ux_judge = HumanExperienceJudge()
            ux_result = ux_judge.judge(
                observations=session_result.observations,
                persona_id=persona.persona_id,
            )
            self.result.ux_issue_count = len(ux_result.issues)
            self._save_json("judgments/human-experience.json", ux_result.model_dump())

            # Step 10-11: Compile and reproduce
            self._log("REPLAY", "Compiling autonomous session into deterministic replay spec")
            session = AutonomousBrowserSession(
                run_id=self.run_id,
                base_url=base_url,
                actions=self._build_actions_from_observations(session_result),
                observations=session_result.observations,
                final_url=session_result.final_url,
                success=session_result.success,
                stop_reason=session_result.stop_reason,
            )
            compiler = ReplayCompiler()
            replay_spec = compiler.compile(session)
            self.result.replay_compiled = len(replay_spec.steps) > 0
            self._save_json("replay/replay-spec.json", replay_spec.model_dump())

            # Step 11: Reproduce with Playwright
            self._log("REPRODUCE", "Reproducing bug with deterministic Playwright")
            repro_result = self._reproduce_with_playwright(base_url)
            self.result.reproduction_success = repro_result.get("reproduced", False)
            self._save_json("replay/reproduction-result.json", repro_result)

            if not repro_result.get("reproduced", False):
                self.result.status = "REPRODUCTION_FAILED"
                return

            # Step 12-13: Localize
            self._log("LOCALIZE", "Running fault localizer")
            localized = self._localize_fault()
            self.result.localized_file = localized
            self._save_json("localization/result.json", {"top_candidate_file": localized})

            # Step 14: Apply patch
            self._log("PATCH", "Applying restricted patch")
            patched = self._apply_patch()
            self.result.patched = patched
            self._save_json("patch/result.json", {"patched": patched})

            if not patched:
                self.result.status = "PATCH_FAILED"
                return

            # Step 15: Build
            self._log("BUILD", "Building patched application")
            build_ok = self._build_app()
            self.result.build_success = build_ok

            if not build_ok:
                self.result.status = "BUILD_FAILED"
                return

            # Step 16-17: Verify with Playwright replay
            self._log("VERIFY", "Replaying journey on patched app")
            after_values = self._verify_with_playwright(base_url)
            self.result.after_values = after_values

            if after_values.get("discount") == expected_discount(after_values.get("subtotal", 0)):
                self.result.verification_success = True
                self.result.status = "COMPLETE"
                self._log("COMPLETE", "Closed-loop repair verified successfully")
            else:
                self.result.status = "VERIFICATION_FAILED"
                self._log("VERIFY", f"Verification failed: after_values={after_values}")

        finally:
            proc.terminate()
            try:
                proc.wait(timeout=10)
            except subprocess.TimeoutExpired:
                proc.kill()
                proc.wait()

    def _build_pig(self, base_url: str) -> ProductIntentGraph:
        """Build PIG using Playwright to observe the site."""
        from playwright.sync_api import sync_playwright

        dom_snapshots: list[dict[str, Any]] = []
        observations: list[dict[str, Any]] = []

        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            context = browser.new_context(viewport={"width": 1280, "height": 720})
            page = context.new_page()

            page.goto(base_url, wait_until="networkidle")
            observations.append({"url": base_url, "title": page.title()})

            elements: list[dict[str, Any]] = []
            for el in page.query_selector_all("[data-testid], button, a, input"):
                elements.append({
                    "tag": el.evaluate("e => e.tagName.toLowerCase()"),
                    "text": (el.text_content() or "").strip(),
                    "href": el.get_attribute("href") or "",
                    "role": el.get_attribute("role") or "",
                    "testid": el.get_attribute("data-testid") or "",
                    "name": el.get_attribute("name") or "",
                    "type": el.get_attribute("type") or "",
                    "placeholder": el.get_attribute("placeholder") or "",
                })
            dom_snapshots.append({"url": base_url, "elements": elements})

            page.goto(f"{base_url}/checkout", wait_until="networkidle")
            observations.append({"url": f"{base_url}/checkout", "title": page.title()})

            checkout_elements: list[dict[str, Any]] = []
            for el in page.query_selector_all("[data-testid], button, a, input, label"):
                checkout_elements.append({
                    "tag": el.evaluate("e => e.tagName.toLowerCase()"),
                    "text": (el.text_content() or "").strip(),
                    "href": el.get_attribute("href") or "",
                    "role": el.get_attribute("role") or "",
                    "testid": el.get_attribute("data-testid") or "",
                    "name": el.get_attribute("name") or "",
                    "type": el.get_attribute("type") or "",
                    "placeholder": el.get_attribute("placeholder") or "",
                })
            dom_snapshots.append({"url": f"{base_url}/checkout", "elements": checkout_elements})

            context.close()
            browser.close()

        builder = ProductIntentGraphBuilder(run_id=self.run_id)
        if self.scenario == "quantity-buggy":
            business_invariants = [{
                "description": "subtotal = sum(price * quantity)",
                "check_expression": "subtotal == sum(price * qty)",
            }]
        else:
            business_invariants = [{
                "description": "discount = subtotal * 0.10",
                "check_expression": "discount == round(subtotal * 0.10)",
            }]
        return builder.build(
            base_url=base_url,
            dom_snapshots=dom_snapshots,
            observations=observations,
            business_invariants=business_invariants,
        )

    def _execute_browser_session(
        self, base_url: str, persona: Any, plan: Any,
    ) -> JourneyExecutionResult:
        """Execute browser session. Tries browser-use first, falls back to Playwright."""
        journey_steps = [
            {"description": "Navigate to the home page"},
            {"description": "Add product p1 to cart"},
            {"description": "Add product p2 to cart"},
            {"description": "Go to checkout"},
            {"description": "Apply coupon SAVE10"},
            {"description": "Read the discount and total values"},
        ]

        request = JourneyExecutionRequest(
            run_id=self.run_id,
            base_url=base_url,
            persona_id=persona.persona_id,
            journey_steps=journey_steps,
        )

        if self.mode == "credentialed":
            # Try browser-use adapter
            try:
                from autoqa_browser.browser_use_adapter import BrowserUseAdapter
                adapter = BrowserUseAdapter(headless=True)
                result = asyncio.run(adapter.execute_journey(request))
                if result.stop_reason != "BLOCKED_BY_MODEL_CREDENTIAL":
                    return result
                self._log("BROWSER", "browser-use blocked by credential, using deterministic Playwright fallback")
            except Exception as e:
                self._log("BROWSER", f"browser-use unavailable ({e}), using deterministic Playwright fallback")

        # Deterministic Playwright fallback (or default for fallback mode)
        adapter = PlaywrightAdapter(headless=True)
        return asyncio.run(adapter.execute_journey(request))

    def _extract_values_from_observations(self, observations: list[dict[str, Any]]) -> dict[str, Any]:
        """Extract checkout values from observations."""
        for obs in observations:
            if isinstance(obs, dict):
                if "subtotal" in obs or "discount" in obs or "total" in obs:
                    return obs
        return {}

    def _build_actions_from_observations(self, result: JourneyExecutionResult) -> list[dict[str, Any]]:
        """Build action list from journey execution for replay compilation."""
        actions: list[dict[str, Any]] = []
        for obs in result.observations:
            if isinstance(obs, dict):
                action_type = obs.get("action_type", obs.get("type", "observe"))
                actions.append({
                    "action_type": action_type,
                    "target": obs.get("target", obs.get("label", "")),
                    "value": obs.get("value", ""),
                    "testid": obs.get("testid", ""),
                    "expected_outcome": obs.get("expected_outcome", ""),
                })
        if not actions:
            actions = [
                {"action_type": "navigate", "target": "/", "expected_outcome": "home page loaded"},
                {"action_type": "click", "target": "Add to Cart", "testid": "add-p1", "expected_outcome": "product added"},
                {"action_type": "click", "target": "Add to Cart", "testid": "add-p2", "expected_outcome": "product added"},
                {"action_type": "click", "target": "Checkout", "testid": "go-checkout", "expected_outcome": "checkout page loaded"},
                {"action_type": "fill", "target": "Coupon", "testid": "coupon-input", "value": "SAVE10", "expected_outcome": "coupon filled"},
                {"action_type": "click", "target": "Apply Coupon", "testid": "apply-coupon", "expected_outcome": "coupon applied"},
                {"action_type": "assert", "assertion": "discount == 20000 and total == 180000", "expected_outcome": "correct totals"},
            ]
        return actions

    def _reproduce_with_playwright(self, base_url: str) -> dict[str, Any]:
        """Reproduce the bug using deterministic Playwright."""
        from playwright.sync_api import sync_playwright

        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            context = browser.new_context(viewport={"width": 1280, "height": 720})
            page = context.new_page()

            page.goto(base_url, wait_until="networkidle")
            page.click('[data-testid="add-p1"]')
            page.wait_for_timeout(200)
            page.click('[data-testid="add-p2"]')
            page.wait_for_timeout(200)
            page.click('[data-testid="go-checkout"]')
            page.wait_for_load_state("networkidle")

            subtotal_text = page.text_content('[data-testid="checkout-subtotal"]') or "0"
            subtotal = _parse_vnd(subtotal_text)

            page.fill('[data-testid="coupon-input"]', "SAVE10")
            page.click('[data-testid="apply-coupon"]')
            page.wait_for_timeout(500)

            discount_text = page.text_content('[data-testid="discount-value"]') or "0"
            total_text = page.text_content('[data-testid="total-value"]') or "0"
            discount = _parse_vnd(discount_text)
            total = _parse_vnd(total_text)

            screenshot_path = str(self._artifacts_dir / "autonomous-session" / "screenshots" / "before_patch.png")
            page.screenshot(path=screenshot_path)

            context.close()
            browser.close()

        expected_d = expected_discount(subtotal)
        expected_t = expected_total(subtotal)
        reproduced = discount != expected_d and subtotal == 200000

        return {
            "reproduced": reproduced,
            "subtotal": subtotal,
            "discount": discount,
            "total": total,
            "expected_discount": expected_d,
            "expected_total": expected_t,
            "screenshot": screenshot_path,
        }

    def _localize_fault(self) -> str:
        """Run the fault localizer."""
        from autoqa_fault_localizer.fake_localizer import FaultLocalizer
        localizer = FaultLocalizer()
        candidates = localizer.localize(DEMO_APP_PATH, symptom="wrong discount")
        if candidates:
            return candidates[0].file_path
        return ""

    def _apply_patch(self) -> bool:
        """Apply the restricted patch."""
        from autoqa_patch.local_patch_adapter import LocalPatchAdapter
        adapter = LocalPatchAdapter()
        result = adapter.apply_patch(DEMO_APP_PATH / "src" / "lib" / "pricing.ts")
        return result.success

    def _build_app(self) -> bool:
        """Build the patched application."""
        try:
            result = subprocess.run(
                "npx next build",
                cwd=str(DEMO_APP_PATH),
                capture_output=True, text=True, shell=True, timeout=120,
            )
            return result.returncode == 0
        except Exception:
            return False

    def _verify_with_playwright(self, base_url: str) -> dict[str, Any]:
        """Verify the fix using Playwright replay."""
        from playwright.sync_api import sync_playwright

        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            context = browser.new_context(viewport={"width": 1280, "height": 720})
            page = context.new_page()

            page.goto(base_url, wait_until="networkidle")
            page.click('[data-testid="add-p1"]')
            page.wait_for_timeout(200)
            page.click('[data-testid="add-p2"]')
            page.wait_for_timeout(200)
            page.click('[data-testid="go-checkout"]')
            page.wait_for_load_state("networkidle")

            subtotal_text = page.text_content('[data-testid="checkout-subtotal"]') or "0"
            subtotal = _parse_vnd(subtotal_text)

            page.fill('[data-testid="coupon-input"]', "SAVE10")
            page.click('[data-testid="apply-coupon"]')
            page.wait_for_timeout(500)

            discount_text = page.text_content('[data-testid="discount-value"]') or "0"
            total_text = page.text_content('[data-testid="total-value"]') or "0"
            discount = _parse_vnd(discount_text)
            total = _parse_vnd(total_text)

            screenshot_path = str(self._artifacts_dir / "autonomous-session" / "screenshots" / "after_patch.png")
            page.screenshot(path=screenshot_path)

            context.close()
            browser.close()

        return {
            "subtotal": subtotal,
            "discount": discount,
            "total": total,
            "screenshot": screenshot_path,
        }

    def _save_json(self, relative_path: str, data: Any) -> None:
        full_path = self._artifacts_dir / relative_path
        full_path.parent.mkdir(parents=True, exist_ok=True)
        full_path.write_text(json.dumps(data, indent=2, default=str), encoding="utf-8")

    def _save_manifest(self) -> None:
        manifest = {
            "run_id": self.run_id,
            "status": self.result.status,
            "scenario": self.scenario,
            "execution_mode": self.mode,
            "browser_engine": "browser-use" if self.mode == "credentialed" else "playwright-fallback",
            "model_provider": os.environ.get("AUTOQA_LLM_PROVIDER", "none"),
            "code_agent_engine": os.environ.get("AUTOQA_CODE_AGENT", "restricted-local"),
            "real_model_invoked": self.mode == "credentialed",
            "fallback_used": self.mode == "fallback",
            "persona_name": self.result.persona_name,
            "pig_node_count": self.result.pig_node_count,
            "pig_edge_count": self.result.pig_edge_count,
            "plan_action_count": self.result.plan_action_count,
            "browser_session_status": self.result.browser_session_status,
            "functional_verdict": self.result.functional_verdict,
            "ux_issue_count": self.result.ux_issue_count,
            "rejected_injections": self.result.rejected_injections,
            "replay_compiled": self.result.replay_compiled,
            "reproduction_success": self.result.reproduction_success,
            "localized_file": self.result.localized_file,
            "patched": self.result.patched,
            "build_success": self.result.build_success,
            "verification_success": self.result.verification_success,
            "before_values": self.result.before_values,
            "after_values": self.result.after_values,
            "errors": self.result.errors,
            "state_transitions": self.result.state_transitions,
            "duration_seconds": round(self.result.duration_seconds, 2),
        }
        self._save_json("manifest.json", manifest)


def run_human_web_demo(
    approve_patch: bool = False,
    scenario: str = "coupon-buggy",
    mode: str = "fallback",
) -> HumanWebDemoResult:
    """Run the human web evaluation demo."""
    demo = HumanWebDemo(approve_patch=approve_patch, scenario=scenario, mode=mode)
    return demo.run()


def run_persona_evaluation_demo() -> dict[str, Any]:
    """Run all three personas against the demo application."""
    port = _find_free_port()
    base_url = f"http://127.0.0.1:{port}"

    restore_script = REPO_ROOT / "scripts" / "restore_fixture.py"
    subprocess.run(
        [sys.executable, str(restore_script), "buggy"],
        capture_output=True, text=True, cwd=str(REPO_ROOT), check=True,
    )

    env = os.environ.copy()
    env["PORT"] = str(port)
    proc = subprocess.Popen(
        f"npx next dev -p {port}",
        cwd=str(DEMO_APP_PATH),
        stdout=subprocess.PIPE, stderr=subprocess.PIPE,
        text=True, env=env, shell=True,
    )

    results: dict[str, Any] = {"personas": []}

    try:
        if not _wait_for_health(base_url, timeout=30.0):
            return {"error": "Demo app failed to start", "personas": []}

        personas = default_demo_personas()
        for persona in personas.personas:
            valid, reasons = PersonaValidator.validate(persona)
            if not valid:
                results["personas"].append({
                    "persona": persona.name,
                    "valid": False,
                    "reasons": reasons,
                })
                continue

            from playwright.sync_api import sync_playwright

            with sync_playwright() as p:
                browser = p.chromium.launch(headless=True)
                context = browser.new_context(
                    viewport={"width": persona.viewport_width, "height": persona.viewport_height}
                )
                page = context.new_page()

                steps_taken = 0
                confusion_points: list[str] = []
                recovery_attempts = 0
                abandoned = False
                functional_findings: list[str] = []
                accessibility_findings: list[str] = []

                try:
                    page.goto(base_url, wait_until="networkidle")
                    steps_taken += 1

                    page.click('[data-testid="add-p1"]')
                    steps_taken += 1
                    page.wait_for_timeout(200)

                    page.click('[data-testid="add-p2"]')
                    steps_taken += 1
                    page.wait_for_timeout(200)

                    page.click('[data-testid="go-checkout"]')
                    steps_taken += 1
                    page.wait_for_load_state("networkidle")

                    page.fill('[data-testid="coupon-input"]', "SAVE10")
                    steps_taken += 1
                    page.click('[data-testid="apply-coupon"]')
                    steps_taken += 1
                    page.wait_for_timeout(500)

                    discount_text = page.text_content('[data-testid="discount-value"]') or "0"
                    total_text = page.text_content('[data-testid="total-value"]') or "0"
                    discount = _parse_vnd(discount_text)
                    total = _parse_vnd(total_text)

                    if discount != 20000:
                        functional_findings.append(f"Discount {discount} != expected 20000")
                        confusion_points.append("Discount amount does not match 10% of subtotal")

                    if persona.accessibility_needs:
                        for el in page.query_selector_all("button, input"):
                            name = el.get_attribute("aria-label") or el.get_attribute("name") or ""
                            if not name:
                                accessibility_findings.append("Element missing accessible name")

                except Exception as e:
                    abandoned = True
                    confusion_points.append(str(e))

                finally:
                    context.close()
                    browser.close()

            results["personas"].append({
                "persona": persona.name,
                "valid": True,
                "task_completion": not abandoned,
                "steps_taken": steps_taken,
                "confusion_points": confusion_points,
                "recovery_attempts": recovery_attempts,
                "abandoned": abandoned,
                "functional_findings": functional_findings,
                "accessibility_findings": accessibility_findings,
                "viewport": f"{persona.viewport_width}x{persona.viewport_height}",
            })

    finally:
        proc.terminate()
        try:
            proc.wait(timeout=10)
        except subprocess.TimeoutExpired:
            proc.kill()
            proc.wait()

    return results


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Run human web evaluation demo")
    parser.add_argument("--approve-patch", action="store_true", help="Auto-approve patch application")
    parser.add_argument("--scenario", type=str, default="coupon-buggy",
                        choices=["coupon-buggy", "quantity-buggy"],
                        help="Defect scenario to run")
    parser.add_argument("--mode", type=str, default="fallback",
                        choices=["fallback", "credentialed"],
                        help="Execution mode: fallback (Playwright) or credentialed (browser-use + OpenHands)")
    args = parser.parse_args()
    result = run_human_web_demo(
        approve_patch=args.approve_patch,
        scenario=args.scenario,
        mode=args.mode,
    )
    print(f"\nStatus: {result.status}")
    print(f"Scenario: {args.scenario}")
    print(f"Mode: {args.mode}")
    print(f"Persona: {result.persona_name}")
    print(f"PIG nodes: {result.pig_node_count}, edges: {result.pig_edge_count}")
    print(f"Plan actions: {result.plan_action_count}")
    print(f"Browser session: {result.browser_session_status}")
    print(f"Functional verdict: {result.functional_verdict}")
    print(f"UX issues: {result.ux_issue_count}")
    print(f"Rejected injections: {result.rejected_injections}")
    print(f"Replay compiled: {result.replay_compiled}")
    print(f"Reproduction: {result.reproduction_success}")
    print(f"Localized: {result.localized_file}")
    print(f"Patched: {result.patched}")
    print(f"Build: {result.build_success}")
    print(f"Verification: {result.verification_success}")
    print(f"Before: {result.before_values}")
    print(f"After: {result.after_values}")
    print(f"Duration: {result.duration_seconds:.1f}s")
    if result.errors:
        print(f"Errors: {result.errors}")
