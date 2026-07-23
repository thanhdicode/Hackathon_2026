# 03 Graphify First Navigation

**Recommended Qoder rule type:** Model Decision  
**Apply when:** Architecture navigation, call chains, blast radius, refactoring, fault localization

- Query Graphify before broad grep or multi-module edits when a fresh graph exists.
- Use scoped `query`, `path`, or `explain`; never load all of graph.json into routine context.
- Check graph revision against current Git HEAD and declare stale or missing graph state.
- Graph INFERRED or AMBIGUOUS edges require corroborating evidence.
