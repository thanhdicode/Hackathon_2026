---
name: symptom-to-source-localization
description: Use when a reproduced user-visible symptom must be mapped to likely source files, symbols, routes, or line ranges.
---

# Symptom To Source Localization

## Overview

Rank causal source candidates.

## Preconditions

- The task scope and authoritative project documents are available.
- Required permissions and evidence sources are identified.

## Workflow

1. Freeze reproduction and evidence.
2. Trace DOM/component, network/route, runtime stack, source map, Graphify, AST, and recent diff signals.
3. Return top candidates with causal paths and calibrated scores.
4. Request more evidence below confidence threshold.

## Evidence requirement

Report the files, graph queries, commands, outputs, artifacts, and confidence supporting the result. Label assumptions explicitly.

## Completion criteria

The workflow steps are complete, required verification has run, and remaining risk is recorded.

## Stop condition

Do not edit source or present an unsupported single guess.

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
