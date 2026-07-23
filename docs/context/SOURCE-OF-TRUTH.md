# Source of Truth

| Topic | Authoritative file |
|---|---|
| Product vision and scope | `docs/00-PROJECT-BRIEF.md` |
| Testable requirements | `docs/01-PRODUCT-REQUIREMENTS.md` |
| System architecture | `docs/02-SYSTEM-ARCHITECTURE.md` |
| Agent responsibilities and protocol | `docs/03-AGENTIC-ARCHITECTURE.md` |
| Data/evidence contracts | `docs/04-DATA-AND-EVIDENCE-MODEL.md`, `packages/contracts/` |
| Security controls | `docs/05-SECURITY-THREAT-MODEL.md` |
| Testing and metrics | `docs/06-TESTING-AND-EVALUATION-STRATEGY.md` |
| Deployment | `docs/08-DEPLOYMENT-ARCHITECTURE.md` |
| Roadmap and gates | `docs/09-ROADMAP-14-30-90.md` |
| Dependency composition | `docs/10-REPO-COMPOSITION-PLAN.md` |
| Risks | `docs/11-RISK-REGISTER.md` |
| Architecture decisions | `docs/adr/` |
| Compact current memory | `docs/context/PROJECT-MEMORY.md` |

## Conflict resolution

1. An Accepted ADR overrides older narrative documentation on the same decision.
2. A testable requirement overrides prose examples.
3. Security policy and explicit deny rules override convenience or agent recommendations.
4. Contract schemas override free-form field descriptions.
5. Unresolved conflicts stop implementation and are recorded in `OPEN-QUESTIONS.md`.
