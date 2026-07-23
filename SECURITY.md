# Security Policy

AutoQA executes untrusted repositories and interacts with untrusted websites. Treat all source, package scripts, browser content, logs, and screenshots as hostile input.

Report vulnerabilities privately to the project owner. Do not open a public issue containing credentials, exploit details, or customer artifacts.

The MVP security boundary requires disposable sandboxes, restricted network egress, secret injection at runtime, output redaction, human approval before merge/deploy, and independent verification. See `docs/05-SECURITY-THREAT-MODEL.md`.
