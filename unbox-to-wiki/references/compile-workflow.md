# Compile/update/inject workflow

1. Resolve the supplied name to a profile under the configured output root.
   Read the full profile and verify identity against aliases, context and dates.
   Missing or ambiguous matches require a scoped clarification.
2. Read the target wiki instructions/evidence rules and existing entity/source
   pages. Preserve existing pages and merge supported updates; do not overwrite.
3. Select durable material using [wiki-compiler-contract.md](wiki-compiler-contract.md).
   Trace external facts to original sources and keep generated interpretation
   separate. Retain full profile provenance and actual paper/page/media locators.
4. For inject, restrict additions to the requested existing entities and facts
   directly about them. A short page is not automatically deficient. Use the
   shared [merge protocol](../../unbox/references/merge-utils.md); report conflicts
   rather than laundering them into a confident sentence.
5. Write authorized pages in the existing schema. Match aliases with identity
   evidence, add valid cross-links, and update relevant index/log records once
   per batch. Retain source URLs; do not manufacture placeholder source records.
6. Validate changed wiki evidence and indexes using the destination repository's
   existing validators. Report verified paths and unresolved evidence. Commit
   only if explicitly included in the user's task; compilation alone is not
   publication or Git authorization.
