---
name: evidence-collection
description: Use when a browser, command, model, build, test, or agent decision must support a defect or verification claim.
---

# Evidence Collection

## Overview

Capture normalized auditable evidence.

## Preconditions

- The task scope and authoritative project documents are available.
- Required permissions and evidence sources are identified.

## Workflow

1. Assign correlation IDs and timestamps.
2. Capture raw artifact, hash, source, and redaction state.
3. Create derived evidence without mutating raw artifacts.
4. Link every inference and verdict to evidence refs.

## Evidence requirement

Report the files, graph queries, commands, outputs, artifacts, and confidence supporting the result. Label assumptions explicitly.

## Completion criteria

The workflow steps are complete, required verification has run, and remaining risk is recorded.

## Stop condition

Stop if required redaction fails or evidence lineage breaks.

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
