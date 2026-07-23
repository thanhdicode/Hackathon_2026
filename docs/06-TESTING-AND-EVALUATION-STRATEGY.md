# Testing and Evaluation Strategy

## Test layers

- Unit: scoring, schemas, redaction, state transitions.
- Contract: agent outputs, evidence lineage, worker API compatibility.
- Integration: browser evidence pipeline, graph queries, sandbox command adapter.
- Browser: deterministic Playwright journeys and assertions.
- Sandbox: egress, filesystem, process, timeout, cleanup, secret isolation.
- End to end: seeded defect from discovery through independent replay.
- Golden: stable evidence normalization and report rendering.
- Prompt regression: fixed tasks, expected structured decisions, injection resistance.
- Mutation: verify that acceptance tests fail when defect or gate is reintroduced.

## Benchmark case format

Each seeded case contains a clean commit, defective commit, persona, journey, hidden expected behavior, ground-truth file/line region, deterministic failing assertion, expected patch characteristics, and regression suite.

## Metrics

| Metric | Definition | MVP target |
|---|---|---:|
| Bug precision | confirmed defects / reported defects | ≥ 0.80 on seeded set |
| Reproduction rate | deterministic reproductions / confirmed defects | ≥ 0.80 |
| File localization top-1 | correct file ranked first | ≥ 0.60 |
| File localization top-3 | correct file in top three | ≥ 0.80 |
| Patch success | patches resolving original assertion | ≥ 0.50 |
| Regression-free patch | successful patches with no affected-suite failure | ≥ 0.90 |
| Closed-loop rate | accepted fixes / benchmark cases | ≥ 0.40 by day 20 |
| False-fix rate | accepted patches not solving true behavior | ≤ 0.05 |
| Agent slop rate | changes outside causal scope | ≤ 0.10 |
| Human acceptance | reviewable patches accepted by developers | ≥ 0.60 |

## Acceptance order

1. Reproduction fails on base commit.
2. Patch scope passes policy.
3. Build succeeds.
4. Narrow regression test passes.
5. Affected unit/integration suite passes.
6. Same browser journey passes.
7. Visual/behavior diff is within approved threshold.
8. Security checks pass.
9. Independent verifier issues `VERIFIED_CANDIDATE`.

A later gate cannot compensate for an earlier failure.
