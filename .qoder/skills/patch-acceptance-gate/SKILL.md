---
name: patch-acceptance-gate
description: Use when evaluating whether a candidate patch may be marked verified or sent for human review.
---

# Patch Acceptance Gate

## Overview

Apply ordered acceptance gates.

## Preconditions

- The task scope and authoritative project documents are available.
- Required permissions and evidence sources are identified.

## Workflow

1. Confirm base reproduction failed.
2. Validate patch scope and clean build.
3. Run narrow, affected, replay, regression, visual/behavior, and security gates.
4. Issue only VERIFIED_CANDIDATE, REJECTED, or HUMAN_REVIEW with evidence.

## Evidence requirement

Report the files, graph queries, commands, outputs, artifacts, and confidence supporting the result. Label assumptions explicitly.

## Completion criteria

The workflow steps are complete, required verification has run, and remaining risk is recorded.

## Stop condition

No later success can override an earlier failed mandatory gate.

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
