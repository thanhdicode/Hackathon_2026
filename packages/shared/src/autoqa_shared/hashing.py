"""Hashing utilities for evidence integrity."""

import hashlib


def sha256_hex(data: str | bytes) -> str:
    """Compute SHA-256 hex digest of the input."""
    if isinstance(data, str):
        data = data.encode("utf-8")
    return hashlib.sha256(data).hexdigest()
