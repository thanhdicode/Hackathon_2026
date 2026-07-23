---
name: brainstorming-and-scope
description: Use when a feature, agent capability, workflow, or architecture change has multiple plausible interpretations or risks uncontrolled scope.
---

# Brainstorming And Scope

## Overview

Turn an idea into a bounded design.

## Preconditions

- The task scope and authoritative project documents are available.
- Required permissions and evidence sources are identified.

## Workflow

1. Identify user outcome and non-negotiable constraints.
2. Separate MVP from later extensions.
3. Compare two or three approaches with trade-offs.
4. Choose one approach and record decisions/assumptions.

## Evidence requirement

Report the files, graph queries, commands, outputs, artifacts, and confidence supporting the result. Label assumptions explicitly.

## Completion criteria

The workflow steps are complete, required verification has run, and remaining risk is recorded.

## Stop condition

Stop before implementation until the design and scope are approved.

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
