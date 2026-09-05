# Unbox to wiki contract

Compile only requested, relevant profiles. Resolve the configured unbox data root
(default `~/outputs/unbox`) and the intended selfOS repository; verify the wiki's
AGENTS.md marker and current evidence rules before writing. Do not assume personal
installation paths. Suggest mode is read-only and uses
[suggest-workflow.md](suggest-workflow.md); compile/update/inject uses
[compile-workflow.md](compile-workflow.md).

## Selection and compression

Keep a concise sourced identity, why the person matters to the user's research,
supported public signals, relevant direction changes and verified network links.
Length is proportional to useful evidence, not a 30–60-line gate. Existing schema
fields remain: title/type/created/updated/sources/tags/aliases/summary/entity_type.
Preserve stable slugs, dates, aliases and the path back to the full profile.

The unbox profile contains model synthesis. Archiving it does not turn it into
primary evidence. Preserve original source URLs and page/time locators, distinguish
self-report and analyst inference, and follow the wiki's source/synthesis rules.
Do not relabel generated commentary as a user-authored record. Unverified claims
are omitted or explicitly unresolved; uncertainty is never removed by compression.

## Names and relationships

Resolve aliases plus institution/paper/date anchors; fuzzy or CJK substring matches
are candidate matches, not proof. Add links only to verified existing entities.
One generated profile citing another is not independent corroboration.

Use [the shared merge protocol](../../unbox/references/merge-utils.md) for duplicate
detection and focused updates. Do not overwrite existing pages for convenience.
An already requested update/inject may proceed within its scope; ask only about
conflicting evidence, ambiguous identity or a new destination.

## Output responsibility

Preserve the wiki's source/analysis separation, update relevant index/log records,
and run its evidence/index validators for affected pages. Return paths, actual
sources and gaps. Reading, suggesting or compiling does not automatically
authorize Git commits, push, new profile research or unrelated wiki enrichment.
