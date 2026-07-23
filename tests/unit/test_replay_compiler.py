"""Tests for replay compiler."""

from __future__ import annotations

from autoqa_browser.replay_compiler import (
    AutonomousBrowserSession,
    ReplayCompiler,
)


def test_autonomous_actions_become_deterministic_replay():
    """Autonomous action sequence should compile into a replay spec."""
    session = AutonomousBrowserSession(
        run_id="test",
        base_url="http://localhost:3000",
        actions=[
            {"action_type": "navigate", "target": "/", "expected_outcome": "home loaded"},
            {"action_type": "click", "target": "Add to Cart", "testid": "add-p1", "expected_outcome": "added"},
            {"action_type": "fill", "target": "Coupon", "testid": "coupon-input", "value": "SAVE10", "expected_outcome": "filled"},
            {"action_type": "click", "target": "Apply Coupon", "testid": "apply-coupon", "expected_outcome": "applied"},
        ],
    )
    compiler = ReplayCompiler()
    spec = compiler.compile(session)

    assert len(spec.steps) == 4
    assert spec.steps[0].action_type == "goto"
    assert spec.steps[1].action_type == "click"
    assert spec.steps[2].action_type == "fill"
    assert spec.steps[3].action_type == "click"


def test_replay_uses_semantic_locators():
    """Replay steps should include semantic targets and accessible names."""
    session = AutonomousBrowserSession(
        run_id="test",
        base_url="http://localhost:3000",
        actions=[
            {"action_type": "click", "target": "Buy Now", "role": "button", "accessible_name": "Buy Now"},
        ],
    )
    compiler = ReplayCompiler()
    spec = compiler.compile(session)

    assert spec.steps[0].semantic_target == "Buy Now"
    assert spec.steps[0].accessible_name == "Buy Now"
    assert spec.steps[0].accessible_role == "button"


def test_replay_uses_fallback_locators():
    """Replay steps should include fallback locators with testid."""
    session = AutonomousBrowserSession(
        run_id="test",
        base_url="http://localhost:3000",
        actions=[
            {"action_type": "click", "target": "Add", "testid": "add-p1"},
        ],
    )
    compiler = ReplayCompiler()
    spec = compiler.compile(session)

    assert '[data-testid="add-p1"]' in spec.steps[0].fallback_locator


def test_playwright_code_generation():
    """The compiler should generate runnable Playwright code."""
    session = AutonomousBrowserSession(
        run_id="test",
        base_url="http://localhost:3000",
        actions=[
            {"action_type": "navigate", "target": "/"},
            {"action_type": "click", "target": "Buy", "testid": "buy-btn"},
        ],
    )
    compiler = ReplayCompiler()
    spec = compiler.compile(session)
    code = compiler.generate_playwright_code(spec)

    assert "sync_playwright" in code
    assert "run_replay" in code
    assert "click" in code


def test_empty_session_produces_empty_spec():
    """An empty session should produce an empty replay spec."""
    session = AutonomousBrowserSession(
        run_id="test",
        base_url="http://localhost:3000",
        actions=[],
    )
    compiler = ReplayCompiler()
    spec = compiler.compile(session)

    assert len(spec.steps) == 0
