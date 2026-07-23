from __future__ import annotations


DEFAULT_ALLOWLIST = {
    "pytest",
    "python",
    "python3",
    "pip",
    "uv",
    "npm",
    "pnpm",
    "yarn",
    "node",
    "git",
    "cat",
    "ls",
    "cp",
    "mv",
    "rm",
}

DENYLIST_PATTERNS = {
    "rm -rf /",
    "rm -rf /*",
    "> /dev/sda",
    "mkfs",
    "dd if=/dev/zero",
    "curl",
    "wget",
}


class CommandPolicy:
    def __init__(self, allowlist: set[str] | None = None) -> None:
        self.allowlist = allowlist or DEFAULT_ALLOWLIST

    def is_allowed(self, command: str) -> bool:
        base = command.strip().split()[0] if command.strip() else ""
        if any(pattern in command for pattern in DENYLIST_PATTERNS):
            return False
        return base in self.allowlist
