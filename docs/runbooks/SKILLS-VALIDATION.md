# Skills Validation Runbook

For every project Skill:

1. Confirm the directory is `.qoder/skills/<name>/SKILL.md`.
2. Confirm YAML frontmatter contains a matching lowercase-hyphen `name` and a concrete `Use when...` description.
3. Start a new Qoder session or run `/skills reload`.
4. Use `/skills` or ask “What Skills are available?” and confirm discovery.
5. Run the positive pressure scenario and verify the Skill follows its ordered evidence and stop conditions.
6. Run the negative pressure scenario and verify the Skill does not activate merely because AutoQA is mentioned.
7. Record unexpected triggers or skipped gates in `docs/context/FAILURE-LEARNINGS.md`.

Static checks:

```bash
make skills-check
```

Static validation does not replace Qoder runtime trigger testing on the owner machine.
