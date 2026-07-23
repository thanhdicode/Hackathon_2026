---
name: receiving-code-review
description: Use when review feedback is received, especially if it is ambiguous, risky, or technically questionable.
---

# Receiving Code Review

## Overview

Evaluate review feedback rigorously.

## Preconditions

- The task scope and authoritative project documents are available.
- Required permissions and evidence sources are identified.

## Workflow

1. Restate the requested change and evidence.
2. Verify the issue against code/tests.
3. Accept, refine, or reject with technical reasoning.
4. Implement only validated feedback and rerun gates.

## Evidence requirement

Report the files, graph queries, commands, outputs, artifacts, and confidence supporting the result. Label assumptions explicitly.

## Completion criteria

The workflow steps are complete, required verification has run, and remaining risk is recorded.

## Stop condition

Do not performatively agree or change unrelated code.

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
