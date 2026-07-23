---
name: reproduce-before-patch
description: Use when any defect is proposed for automated or agent-assisted repair.
---

# Reproduce Before Patch

## Overview

Enforce the reproduction gate.

## Preconditions

- The task scope and authoritative project documents are available.
- Required permissions and evidence sources are identified.

## Workflow

1. Define expected behavior and fixture.
2. Create deterministic failing replay.
3. Run on base commit multiple times and record stability.
4. Freeze script, environment, evidence hashes, and failure output.

## Evidence requirement

Report the files, graph queries, commands, outputs, artifacts, and confidence supporting the result. Label assumptions explicitly.

## Completion criteria

The workflow steps are complete, required verification has run, and remaining risk is recorded.

## Stop condition

No patch agent access until the gate passes or a human approves probabilistic mode.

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
