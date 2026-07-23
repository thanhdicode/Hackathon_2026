#!/usr/bin/env python3
"""Generate service scaffolds and Docker infrastructure using part2 templates."""
from __future__ import annotations

import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

spec = importlib.util.spec_from_file_location(
    "part2", ROOT / "scripts" / "bootstrap" / "generate-architecture-code-part2.py"
)
part2 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(part2)

write = part2.write
pyproject = part2.pyproject
package_init = part2.package_init


def write_service(
    name: str,
    import_name: str,
    deps: list[str],
    exports: list[str],
    modules: dict[str, str],
) -> None:
    write(f"services/{name}/pyproject.toml", pyproject(import_name, import_name, deps), overwrite=False)
    write(f"services/{name}/src/{import_name}/__init__.py", package_init(import_name, exports), overwrite=False)
    for module, content in modules.items():
        write(f"services/{name}/src/{import_name}/{module}.py", content, overwrite=False)


def main() -> None:
    write_service(
        "control-plane",
        "autoqa_control_plane",
        ["autoqa-shared", "autoqa-contracts", "autoqa-agent-protocol"],
        ["ports"],
        {"ports": part2.control_plane_ports()},
    )
    write_service(
        "orchestrator",
        "autoqa_orchestrator",
        ["autoqa-shared", "autoqa-contracts", "autoqa-agent-protocol"],
        ["state_machine"],
        {"state_machine": part2.orchestrator_state_machine()},
    )
    write_service(
        "repository-analyzer",
        "autoqa_repository_analyzer",
        ["autoqa-shared", "autoqa-contracts"],
        ["ports", "analyzer"],
        {
            "ports": part2.repository_analyzer_ports(),
            "analyzer": part2.repository_analyzer_analyzer(),
        },
    )
    write_service(
        "fault-localizer",
        "autoqa_fault_localizer",
        ["autoqa-shared", "autoqa-contracts"],
        ["ports", "models", "fake_localizer"],
        {
            "ports": part2.fault_localizer_ports(),
            "models": part2.fault_localizer_models(),
            "fake_localizer": part2.fault_localizer_fake(),
        },
    )
    write_service(
        "verifier",
        "autoqa_verifier",
        ["autoqa-shared", "autoqa-contracts", "autoqa-product-model"],
        ["replay_port", "playwright_replay", "stagehand_replay", "verification_gate"],
        {
            "replay_port": part2.verifier_replay_port(),
            "playwright_replay": part2.verifier_playwright_replay(),
            "stagehand_replay": part2.verifier_stagehand_replay(),
            "verification_gate": part2.verifier_gate(),
        },
    )

    # Patch worker already has pyproject; add modules only.
    write(
        "services/patch-worker/src/autoqa_patch/__init__.py",
        package_init("autoqa_patch", ["patch_models", "ports", "openhands_adapter", "fake_code_agent", "sandbox_policy", "command_policy"]),
        overwrite=False,
    )
    write("services/patch-worker/src/autoqa_patch/patch_models.py", part2.patch_worker_models(), overwrite=False)
    write("services/patch-worker/src/autoqa_patch/ports.py", part2.patch_worker_ports(), overwrite=False)
    write("services/patch-worker/src/autoqa_patch/openhands_adapter.py", part2.patch_worker_openhands_adapter(), overwrite=False)
    write("services/patch-worker/src/autoqa_patch/fake_code_agent.py", part2.patch_worker_fake_code_agent(), overwrite=False)
    write("services/patch-worker/src/autoqa_patch/sandbox_policy.py", part2.patch_worker_sandbox_policy(), overwrite=False)
    write("services/patch-worker/src/autoqa_patch/command_policy.py", part2.patch_worker_command_policy(), overwrite=False)

    # Docker
    write("infra/docker/docker-compose.yml", part2.docker_compose())
    write("infra/docker/control-plane.Dockerfile", part2.dockerfile("control-plane", "autoqa_control_plane"))
    write("infra/docker/browser-worker.Dockerfile", part2.dockerfile("browser-worker", "autoqa_browser"))
    write("infra/docker/patch-worker.Dockerfile", part2.dockerfile("patch-worker", "autoqa_patch"))
    write("infra/docker/verifier.Dockerfile", part2.dockerfile("verifier", "autoqa_verifier"))
    write("infra/docker/web.Dockerfile", part2.dockerfile("web", "placeholder"))
    write("infra/docker/README.md", part2.docker_readme())

    print("services and docker generated")


if __name__ == "__main__":
    main()
