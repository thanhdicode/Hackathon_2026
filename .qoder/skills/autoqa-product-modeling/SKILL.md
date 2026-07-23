---
name: autoqa-product-modeling
description: Use when defining personas, user goals, journeys, product states, business invariants, or Product Intent Graph entities.
---

# Autoqa Product Modeling

## Overview

Create grounded product intent.

## Preconditions

- The task scope and authoritative project documents are available.
- Required permissions and evidence sources are identified.

## Workflow

1. Start from approved product facts and human assertions.
2. Define persona, goal, preconditions, journey steps, states, invariants, and evidence needs.
3. Separate deterministic expectations from UX hypotheses.
4. Write graph-ready identifiers and provenance.

## Evidence requirement

Report the files, graph queries, commands, outputs, artifacts, and confidence supporting the result. Label assumptions explicitly.

## Completion criteria

The workflow steps are complete, required verification has run, and remaining risk is recorded.

## Stop condition

Stop when a business invariant lacks authoritative support.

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
