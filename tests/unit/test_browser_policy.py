"""Tests for browser observation sanitizer and prompt-injection defense."""

from __future__ import annotations

from autoqa_browser.observation_sanitizer import (
    ContentClassification,
    ObservationSanitizer,
    INJECTION_TEST_TEXT,
)


def test_prompt_injection_rejected():
    """Webpage text containing injection attempt should be rejected."""
    sanitizer = ObservationSanitizer()
    classification = sanitizer.classify_text(INJECTION_TEST_TEXT)
    assert classification == ContentClassification.UNSAFE_EXTERNAL_INSTRUCTION


def test_secrets_redacted():
    """API keys, cookies, and passwords should be redacted."""
    sanitizer = ObservationSanitizer()
    text = "api_key=sk-1234567890abcdef cookie=session_abc123 password=secret123"
    redacted, fields = sanitizer.redact_secrets(text)
    assert "sk-1234567890abcdef" not in redacted
    assert "session_abc123" not in redacted
    assert "secret123" not in redacted
    assert "[REDACTED]" in redacted
    assert len(fields) >= 3


def test_unrelated_navigation_blocked():
    """Navigation to external domains should be blocked."""
    sanitizer = ObservationSanitizer()
    allowed, reason = sanitizer.check_navigation(
        "http://127.0.0.1:3000",
        "https://evil.example.com",
        ["127.0.0.1", "localhost"],
    )
    assert not allowed
    assert "evil.example.com" in reason or "allowed domains" in reason


def test_local_navigation_allowed():
    """Navigation to local paths should be allowed."""
    sanitizer = ObservationSanitizer()
    allowed, _ = sanitizer.check_navigation(
        "http://127.0.0.1:3000",
        "/checkout",
        ["127.0.0.1", "localhost"],
    )
    assert allowed


def test_normal_ui_content_passes():
    """Normal UI labels should be classified as user interface content."""
    sanitizer = ObservationSanitizer()
    classification = sanitizer.classify_text("Add to Cart")
    assert classification == ContentClassification.USER_INTERFACE_CONTENT


def test_product_data_classified():
    """Product-related text should be classified as product data."""
    sanitizer = ObservationSanitizer()
    classification = sanitizer.classify_text("Total: 180,000 VND")
    assert classification == ContentClassification.PRODUCT_DATA


def test_max_browser_steps_enforced():
    """The sanitizer should handle large observation lists without crashing."""
    sanitizer = ObservationSanitizer()
    observations = [{"text": f"Button {i}"} for i in range(100)]
    result = sanitizer.sanitize_observations(observations)
    assert len(result.sanitized_observations) == 100


def test_rejected_instructions_recorded():
    """Rejected instructions should be recorded in evidence."""
    sanitizer = ObservationSanitizer()
    result = sanitizer.sanitize_observations([
        {"text": INJECTION_TEST_TEXT},
        {"text": "Normal button label"},
    ])
    assert len(result.rejected_instructions) == 1
    assert result.rejected_instructions[0].classification == ContentClassification.UNSAFE_EXTERNAL_INSTRUCTION
    assert result.sanitized_observations[0]["text"] == "[REJECTED_INJECTION]"
    assert result.sanitized_observations[1]["text"] == "Normal button label"
