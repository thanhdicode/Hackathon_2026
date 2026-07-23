# 07 Reproduce Before Patch

**Recommended Qoder rule type:** Always Apply  
**Apply when:** Bugfix and patch work

- No source edit is allowed until a failing deterministic reproduction is frozen.
- The reproduction must fail on the base commit and identify the expected behavior.
- Intermittent reproduction requires human approval and a documented reliability score.
