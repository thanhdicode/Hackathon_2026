# Project Brief

## Problem

Browser QA tools can discover and report failures, while coding agents can patch issues described in tickets. The missing bridge is a trustworthy system that discovers a user-visible failure itself, reproduces it, maps the symptom to source code, patches the smallest causal region, and proves the same journey now works.

## Vision

AutoQA acts as an autonomous product engineer: it understands user intent, uses the real product, captures auditable evidence, repairs verified defects in a sandbox, and returns a reviewable patch plus before/after proof.

## Target users

- Startup teams without dedicated QA capacity.
- Product engineers responsible for release quality.
- QA engineers who need scalable exploratory coverage.
- Engineering managers who need evidence and review boundaries, not unreviewed automation.

## Jobs to be done

1. Find failures that scripted tests did not anticipate.
2. Explain how a user-visible symptom connects to code.
3. Produce a minimal patch that a developer can review.
4. Prove the fix with deterministic replay and regression checks.
5. Preserve run history and reusable bug/fix knowledge.

## Category

**Closed-loop autonomous product engineering**, not a chatbot, generic coding agent, browser macro, or test-case generator.

## Why a normal chatbot cannot replace it

The product requires browser and sandbox state, long-running tool execution, runtime evidence, repository graph traversal, code modification, build/test execution, and independent replay. A text-only answer is not a deliverable.

## MVP scope

- Target stack: Next.js/React frontend plus Node.js or Python API.
- One demo repository and one seeded functional defect.
- Browser-use exploration, Playwright deterministic replay, a constrained patch adapter, and a rule-based acceptance gate.
- Human approval before merge and deployment.

## Out of scope

- Native mobile and desktop automation.
- Unbounded website crawling.
- Automatic production merge/deploy.
- Arbitrary language stacks.
- Training a new foundation model.
- Running three competing browser frameworks in parallel.

## Success criteria

- A real journey reproduces a seeded bug before patching.
- The localizer ranks the correct file in its top three candidates.
- A minimal source change is produced in an isolated workspace.
- Build and deterministic replay succeed after patching.
- Before/after evidence, code diff, trace, and verdict are exported.
- The verifier is independent from the patch agent.

## Definitions of done

### 14 days

One complete browser→evidence→reproduction→file localization→patch→rebuild→replay loop works live on the demo app.

### 30 days

Twenty to thirty seeded cases cover functional, visual, and accessibility defects; three to five external teams test the system; observability and false-fix controls are measurable.

### 90 days

ProductFixBench, a proprietary symptom-to-source dataset, GitHub App integration, multi-stack adapters, CI/CD quality gates, and enterprise security controls exist.
