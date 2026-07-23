import json
from pathlib import Path


def test_graph_status_recorded() -> None:
    status_path = Path(__file__).resolve().parents[2] / "graphify-out" / "STATUS.json"
    assert status_path.exists()
    data = json.loads(status_path.read_text(encoding="utf-8"))
    assert "state" in data

def test_graph_freshness_tracks_commit() -> None:
    status_path = Path(__file__).resolve().parents[2] / "graphify-out" / "STATUS.json"
    data = json.loads(status_path.read_text(encoding="utf-8"))
    assert "commit_sha" in data or "graph_commit" in data
