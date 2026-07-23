"""Credentialed tests for real browser-use and OpenHands execution.

These tests only run when real API credentials are available.
When credentials are absent, they report NOT_EXECUTED_MISSING_CREDENTIAL
— they are never reported as passed or skipped.

To enable:
    export AUTOQA_LLM_API_KEY=your-key
    export AUTOQA_LLM_PROVIDER=google
    export AUTOQA_LLM_MODEL=gemini-2.0-flash
    export OPENHANDS_API_KEY=your-openhands-key
    pytest tests/credentialed/ -v
"""
