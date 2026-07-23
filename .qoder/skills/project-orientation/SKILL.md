---
name: project-orientation
description: Use when starting work in this repository or when project context, architecture, or current priorities are unclear.
---

# Project Orientation

## Overview

Orient to the project before action.

## Preconditions

- The task scope and authoritative project documents are available.
- Required permissions and evidence sources are identified.

## Workflow

1. Read AGENTS.md and SOURCE-OF-TRUTH.md.
2. Read PROJECT-MEMORY and the relevant requirement/ADR.
3. Check Git status, branch, graph freshness, and prerequisite state.
4. Summarize scope, constraints, acceptance, and blockers before editing.

## Evidence requirement

Report the files, graph queries, commands, outputs, artifacts, and confidence supporting the result. Label assumptions explicitly.

## Completion criteria

The workflow steps are complete, required verification has run, and remaining risk is recorded.

## Stop condition

Do not edit until authoritative context and active branch are known.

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
