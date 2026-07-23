"""ID generation utilities."""

from uuid import uuid4


def new_id() -> str:
    """Generate a new unique ID."""
    return str(uuid4())


def new_run_id() -> str:
    """Generate a new run ID with a prefix."""
    return f"run-{uuid4()}"
