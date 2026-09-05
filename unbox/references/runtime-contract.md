# Unbox runtime contract

Select person, entity or backfill from the user's request. These are skill modes,
not required slash commands. Research only the requested objects; a paper URL can
supply author identities without automatically requesting a profile of every author.
Reuse supplied scope; ask only if ambiguous identity or batch size materially changes work.

## Inputs and output ownership

Read paper author lists with an available native reader, scholarly integration or
optional source adapter. Names, URLs and local lists are all valid input.
Resolve namesakes using affiliation, paper, coauthors and dated identity anchors.

Default output root is `~/outputs/unbox`, expanded to an absolute path. Honor a
configured output root. Person profiles: `profiles/{slug}.md`; entities:
`entities/{slug}.md`; overviews: `overviews/_overview.md` or a batch-specific name.
Backfill deltas: `profiles/_backfill_{slug}.md`.
Use stable, collision-checked slugs; do not collapse different non-ASCII names
to the same empty slug. Preserve existing files and write incremental findings
when profile creation is requested. A read-only query or dry-run makes no writes.

## Execution

Read [search-playbook.md](search-playbook.md) and the selected role:
[person](subagent-prompt.md), [entity](entity-subagent-prompt.md), or
[backfill](backfill-prompt.md). The role works in the main thread. If delegation
is available and appropriate, assign independent people/questions with their
identity anchors, evidence requirements and separate output targets. One writer
merges each profile; do not concurrently drive a shared browser session. Use
available limits and observed throttling, not a fixed agent count or bypass mode.

For a batch, assemble a brief overview linking actual generated files using
paths relative to the overview (for example `../profiles/{slug}.md`).
Report source coverage, unfinished leads and output paths.

## Backfill

Read the existing profile and select relevant missing information or unresolved
leads. A missing heading alone does not prove research is needed. Reuse stable
identity anchors, but recheck conflicts, doubtful matches and time-sensitive facts.
A dry-run reports proposed gaps and stops. Prioritize actionable evidence gaps,
not a fixed search quota. Use [merge-utils.md](merge-utils.md) for idempotent
deltas and provenance; preserve the existing report's structure.
Report additions, resolved leads and still-pending questions separately.
