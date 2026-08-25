---
name: unbox-graph
description: Use when synchronizing, exporting, enriching, or reasoning over the researcher relationship graph. Triggers on /unbox-graph, graph sync, graph enrich, graph think, 更新图谱, 图谱分析, 交叉验证.
---

# Unbox Graph

Read `references/graph-contract.md` for the graph schema and mode-specific
invariants. Prefer the deterministic interface in `../scripts/graph_sync.py`
for sync/validation rather than reproducing graph mutations in prose.

Choose one mode: `sync`, `export`, `enrich`, or `think`. Preview affected nodes
and edges before writing. Preserve manual fields, stable IDs, provenance, and
existing relationships unless stronger evidence supersedes them.

For enrichment, separate candidate extraction from mutation. For reasoning,
return ranked candidates and the graph features supporting them; do not present
structural proximity as a real-world relationship without evidence.
