---
name: cloud-run-deployment
description: Use when containerizing or deploying AutoQA control plane, browser workers, patch jobs, verifier jobs, queues, storage, secrets, or IAM on Google Cloud.
---

# Cloud Run Deployment

## Overview

Deploy with isolation and rollback.

## Preconditions

- The task scope and authoritative project documents are available.
- Required permissions and evidence sources are identified.

## Workflow

1. Map service/job boundary and service accounts.
2. Set timeout, concurrency, idempotency, egress, secrets, and cleanup.
3. Deploy immutable revision and run smoke/security tests.
4. Record rollback command and cost assumptions.

## Evidence requirement

Report the files, graph queries, commands, outputs, artifacts, and confidence supporting the result. Label assumptions explicitly.

## Completion criteria

The workflow steps are complete, required verification has run, and remaining risk is recorded.

## Stop condition

Do not deploy production or broaden IAM without human approval.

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
