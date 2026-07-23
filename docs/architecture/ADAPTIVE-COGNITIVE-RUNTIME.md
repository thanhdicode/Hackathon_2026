# Adaptive Cognitive Runtime

The runtime is an internal capability, not the MVP product category. It improves AutoQA quality and cost by choosing the least expensive reliable strategy for each step.

## Decisions

- Task complexity and risk class.
- Deterministic parser/tool versus model.
- Fast versus strong model.
- Multimodal requirement.
- Candidate count, critic, verifier, and retry count.
- Budget, timeout, escalation, and stop condition.
- Relevant memory retrieval.

## Routing policy

| Task | Default | Escalation |
|---|---|---|
| DOM/network parsing | deterministic code | fast model for ambiguity |
| Persona/journey draft | fast model | human approval for invariants |
| Visual ambiguity | multimodal fast model | stronger multimodal model |
| Root-cause ranking | graph/AST/rules first | strong reasoning model |
| Patch generation | coding model in constrained scope | human review or alternate candidate |
| Verification | deterministic build/tests/replay | independent model explains failures only |
| Final acceptance | rule-based gate | human decision; never model override |

## Anti-groupthink

Independent verifier context excludes patch-agent rationale until after deterministic results. Multiple models do not count as independent evidence when they share the same unverified input.

## Learning

Only verified outcomes update routing statistics and bug/fix memory. Failed or human-rejected patches are stored as negative examples with provenance and expiry.
