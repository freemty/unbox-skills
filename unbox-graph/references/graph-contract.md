# Graph contract

Use the configured unbox output root (default `~/outputs/unbox`) and preserve the
existing graph schema: nodes with stable IDs/identity/has_profile/mentioned_in,
edges with source/target/type/evidence. Advisor edges are directed; collaborator,
colleague and sibling relations may be symmetric. Existing manual fields survive.
Topology is not proof of a real-world relationship. Do not infer personal
relationships from headings, coappearance or similarity.

## Sync and export

Read [sync-script.md](sync-script.md). Run the bundled script with an explicit
data root and preview before an authorized apply. Do not execute an old copied
script from a personal output directory. Review ambiguous name matches and
evidence; a heuristic parser's output is a candidate relationship, not independent
verification. Export an existing graph only in the requested format/destination.

## Enrich

Use existing profile evidence only unless the user additionally requests source
verification. Match names using known aliases, institution and dates. Independent
groups may be read by subagents if available, but one writer owns each profile.
Without delegation, complete the same extraction and merge in the main thread.

For each candidate retain SOURCE profile, ABOUT identity, TYPE, FACT and CONTEXT.
Classify it as new, duplicate or conflicting. Use the shared
[merge protocol](../../unbox/references/merge-utils.md) for idempotency and source
markers. Preserve structure, report actual additions and unresolved conflicts.
No automatic new web research, wiki write or commit follows graph enrichment.

## Think

Read-only metrics can identify unprofiled boundary nodes, dense clusters, bridge
nodes and temporal gaps. State the scoring features, dates and data coverage.
Recommend candidates based on the user's question, not fixed profile counts.
Missing temporal fields cannot support temporal claims. Recommendations do not
authorize profiling the suggested people.
