from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class SandboxPolicy:
    network_mode: str = "none"
    read_only_mounts: list[str] = field(default_factory=list)
    writable_workspace: str | None = None
    run_as_root: bool = False
    allowed_hosts: list[str] = field(default_factory=list)
    cpu_limit: str | None = None
    memory_limit: str | None = None
    timeout_seconds: float = 300.0

    def allows_host(self, host: str) -> bool:
        return host in self.allowed_hosts
