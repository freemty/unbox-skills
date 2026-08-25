---
name: unbox
description: Use when profiling a researcher or entity beyond publications, including identity, chronology, personality signals, network, and unresolved gaps. Triggers on /unbox, 开盒, researcher profile, 'who is this author', backfill, 补全, company profile, 'survey this company', org profile.
---

# Unbox

Read `references/runtime-contract.md` after selecting `person`, `entity`, or
`backfill` mode. Load only the corresponding search and subagent references.

## Contract

- Anchor identity before research and isolate namesakes explicitly.
- Search primary/personal sources first; label blocked or unverified claims.
- Keep evidence, inference, and open questions separate.
- Preserve source URLs and dates in the output.
- Use independent research branches when available, then one writer merges the
  profile.

Write outputs to the configured unbox output root. Report coverage gaps rather
than filling them from search snippets.
