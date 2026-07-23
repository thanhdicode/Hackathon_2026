# Rules Manifest

Qoder official documentation describes rule types as project configuration selected in the Rules UI. The Markdown files here remain usable as project rules or `@rule` references; configure the recommended type from the table below on the owner machine.

| File | Recommended type | Trigger |
|---|---|---|
| `00-core-project-rules.md` | Always Apply | All work |
| `01-source-of-truth.md` | Always Apply | All work |
| `02-architecture-governance.md` | Model Decision | Architecture, contracts, cross-module changes |
| `03-graphify-first-navigation.md` | Model Decision | Architecture navigation, call chains, blast radius, refactoring, fault localization |
| `04-specification-first.md` | Model Decision | Feature, interface, or multi-step implementation |
| `05-testing-and-tdd.md` | Model Decision | Feature and bugfix implementation |
| `06-systematic-debugging.md` | Model Decision | Unexpected behavior, failing tests, flaky automation |
| `07-reproduce-before-patch.md` | Always Apply | Bugfix and patch work |
| `08-verification-before-completion.md` | Always Apply | Completion claims |
| `09-security-and-secrets.md` | Always Apply | All work |
| `10-agent-tool-boundaries.md` | Always Apply | Agent delegation |
| `11-documentation-memory.md` | Model Decision | Milestones, decisions, failures |
| `12-browser-agent-rules.md` | Specific Files | Browser workers, journeys, Playwright and browser-use adapters |
| `13-fault-localization-rules.md` | Specific Files | Fault localizer and repository analysis |
| `14-code-review.md` | Model Decision | Reviewing candidate changes |
| `15-dependency-management.md` | Model Decision | Adding or upgrading dependencies |
| `16-demo-readiness.md` | Apply Manually | Hackathon demo preparation |
