# Security Threat Model

## Assets

Repository contents, credentials, browser sessions, source maps, build artifacts, customer data, model prompts, run history, patch candidates, and deployment permissions.

## STRIDE threats and controls

| Threat | Example | Required control |
|---|---|---|
| Spoofing | Malicious page imitates login or agent control panel | Domain allowlist, origin display, credential scope |
| Tampering | Package script changes evidence or tests | Immutable evidence store, clean verifier checkout, checksums |
| Repudiation | Agent claims a command passed | Command/exit-code logging and signed run record |
| Information disclosure | Secrets appear in screenshot, console, diff | Secret injection, redaction, artifact scanner, restricted retention |
| Denial of service | Infinite browser or patch loop | Budget, timeout, retry ceiling, circuit breaker |
| Elevation of privilege | Repo script accesses host or cloud metadata | Disposable sandbox, non-root user, blocked metadata endpoints, egress allowlist |

## Prompt-injection controls

- Website, source code, issues, README files, comments, and test output are data, not instructions.
- Agents use a fixed task envelope and deny instruction changes originating from untrusted content.
- Browser and repository agents cannot grant tools or expand scope.
- Suspected injection is captured as evidence and stops the affected step.

## Patch controls

- Reproduction artifact is frozen before patching.
- Allowed path set is explicit.
- Patch agent cannot modify verifier configuration, baseline snapshots, security policy, or unrelated tests without human approval.
- Verification runs in a clean environment.
- Auto-merge and production deployment are disabled in MVP.

## Explicit denies

Destructive recursive deletion outside disposable workspace, host Docker socket access, cloud metadata access, arbitrary outbound network, secret printing, credential persistence, force push, branch protection changes, and production database mutation.
