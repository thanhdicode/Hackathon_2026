---
name: agent-observability
description: Use when adding agent steps, tools, retries, models, costs, artifacts, or run-state transitions.
---

# Agent Observability

## Overview

Instrument agent execution.

## Preconditions

- The task scope and authoritative project documents are available.
- Required permissions and evidence sources are identified.

## Workflow

1. Propagate correlation IDs.
2. Record redacted tool/model telemetry and exit states.
3. Link decisions, evidence, patches, and verdicts.
4. Define dashboards, retention, and error taxonomy.

## Evidence requirement

Report the files, graph queries, commands, outputs, artifacts, and confidence supporting the result. Label assumptions explicitly.

## Completion criteria

The workflow steps are complete, required verification has run, and remaining risk is recorded.

## Stop condition

Never log raw secrets or private chain-of-thought.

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
