from pathlib import Path


REQUIRED_SERVICES = [
    "postgres", "redis", "control-plane", "browser-worker",
    "patch-worker", "verifier", "web",
]


def test_compose_has_required_services() -> None:
    compose = Path(__file__).resolve().parents[2] / "infra" / "docker" / "docker-compose.yml"
    text = compose.read_text(encoding="utf-8")
    for svc in REQUIRED_SERVICES:
        assert f"{svc}:" in text, f"missing service {svc}"


def test_compose_omits_host_docker_socket() -> None:
    compose = Path(__file__).resolve().parents[2] / "infra" / "docker" / "docker-compose.yml"
    text = compose.read_text(encoding="utf-8")
    assert "/var/run/docker.sock" not in text
    assert "docker.sock" not in text
