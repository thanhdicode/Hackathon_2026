---
name: security-review
description: Use when code handles untrusted repositories, websites, credentials, browser sessions, shell commands, networking, storage, or deployment.
---

# Security Review

## Overview

Review trust boundaries and abuse paths.

## Preconditions

- The task scope and authoritative project documents are available.
- Required permissions and evidence sources are identified.

## Workflow

1. Identify assets, actors, entry points, and privileges.
2. Test prompt injection, egress, secret, sandbox, and destructive-action controls.
3. Check deny-by-default and approval boundaries.
4. Record severity, evidence, mitigation, and residual risk.

## Evidence requirement

Report the files, graph queries, commands, outputs, artifacts, and confidence supporting the result. Label assumptions explicitly.

## Completion criteria

The workflow steps are complete, required verification has run, and remaining risk is recorded.

## Stop condition

Critical unresolved findings block completion.

## Common failures

- Skipping authoritative context.
- Treating a model judgment as deterministic proof.
- Expanding scope without approval.
- Claiming success before reading command output.

## Pressure scenarios

1. **Positive trigger:** A task explicitly matching this Skill must trigger it and complete the ordered evidence/verification steps.
2. **Negative trigger:** A nearby but out-of-scope task must not use this Skill merely because the project name is AutoQA.

## Version

Project-authored v1.0 — 2026-07-23.
