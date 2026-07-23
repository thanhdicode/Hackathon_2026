import re
from pathlib import Path


def test_no_secrets_in_product_code() -> None:
    patterns = [
        re.compile(r'sk-[0-9A-Za-z]{20,}'),
        re.compile(r'gh[pousr]_[0-9A-Za-z]{20,}'),
        re.compile(r'AIza[0-9A-Za-z_-]{30,}'),
    ]
    root = Path(__file__).resolve().parents[2]
    for p in (root / "packages").rglob("*.py"):
        text = p.read_text(encoding="utf-8", errors="ignore")
        for pattern in patterns:
            match = pattern.search(text)
            assert not match, f"possible secret in {p}: {match.group(0)[:18]}"
