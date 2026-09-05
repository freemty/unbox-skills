# Changelog

## [1.1.0] - 2026-09-05

- Replace forced search chains and personal tool paths with question/capability routing.
- Preserve identity anchors, dated timelines, relationship evidence, incremental
  recovery and output formats; label speech, visuals and inference separately.
- Remove broken graph prompt references and duplicated script implementation.
- Graph sync now requires --root; --dry-run is read-only, manual data is preserved,
  writes are atomic and extraction failure cannot publish partial data. Overview
  headings no longer imply couples; unknown mentions do not imply collaboration.
- Wiki compilation preserves primary-source provenance and does not auto-commit.
- Three offline graph regressions cover idempotence, homonyms, manual preservation,
  unavailable roots, malformed data and unsupported relationship inferences.
