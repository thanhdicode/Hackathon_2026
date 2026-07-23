---
name: graphify-navigation
description: Use when understanding architecture, tracing call paths, analyzing dependencies or blast radius, preparing refactors, or localizing faults in a repository with Graphify output.
---

# Graphify Navigation

## Overview

Query the repository graph safely.

## Preconditions

- The task scope and authoritative project documents are available.
- Required permissions and evidence sources are identified.

## Workflow

1. Check graph exists and matches Git HEAD.
2. Use `graphify query`, `path`, or `explain` with a bounded token budget.
3. Corroborate inferred/ambiguous edges with source or runtime evidence.
4. Record query and cited file:line paths.

## Evidence requirement

Report the files, graph queries, commands, outputs, artifacts, and confidence supporting the result. Label assumptions explicitly.

## Completion criteria

The workflow steps are complete, required verification has run, and remaining risk is recorded.

## Stop condition

Do not load the full graph into context or treat inferred edges as facts.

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
