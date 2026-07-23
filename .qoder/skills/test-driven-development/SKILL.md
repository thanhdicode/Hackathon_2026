---
name: test-driven-development
description: Use when implementing any feature or bugfix with testable behavior.
---

# Test Driven Development

## Overview

Apply red-green-refactor.

## Preconditions

- The task scope and authoritative project documents are available.
- Required permissions and evidence sources are identified.

## Workflow

1. Write the smallest failing test.
2. Run it and confirm the failure is caused by missing/incorrect behavior.
3. Implement the minimum change.
4. Run narrow then affected tests; refactor only while green.

## Evidence requirement

Report the files, graph queries, commands, outputs, artifacts, and confidence supporting the result. Label assumptions explicitly.

## Completion criteria

The workflow steps are complete, required verification has run, and remaining risk is recorded.

## Stop condition

Stop if the test passes before the change or the failure is unrelated.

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
