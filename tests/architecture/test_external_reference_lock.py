import json
from pathlib import Path


def test_lock_contains_all_repositories() -> None:
    lock_path = Path(__file__).resolve().parents[2] / "external" / "REFERENCE_LOCK.json"
    lock = json.loads(lock_path.read_text(encoding="utf-8"))
    names = {e["name"] for e in lock}
    assert names >= {"browser-use", "openhands", "uxagent", "stagehand"}

def test_lock_entries_have_required_fields() -> None:
    lock_path = Path(__file__).resolve().parents[2] / "external" / "REFERENCE_LOCK.json"
    lock = json.loads(lock_path.read_text(encoding="utf-8"))
    for entry in lock:
        assert entry["commit"]
        assert entry["license"]
        assert entry["cloned_at"]
        assert entry["status"] == "CLONED"
