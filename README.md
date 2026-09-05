# unbox-skills

Version 1.1.0. Three portable skills: researcher/entity investigation (`unbox`),
relationship graph maintenance (`unbox-graph`) and selective selfOS compilation
(`unbox-to-wiki`).

Organize research around unresolved questions. Reuse established identity anchors
but recheck conflicts and time-sensitive claims. Native readers/browser/CUA and
optional CLIs are interchangeable acquisition paths, not a mandatory search chain.
Delegate only independent questions when supported and authorized; main-thread
execution is valid. Keep source dates, exact URLs, quoted speaker/time intervals,
observed video coverage and analyst inferences distinct.

## Install and invoke

Codex: use the yuanbo-skills plugin marketplace and
`$unbox-skills:unbox` (or the skill selector). Do not register duplicate global
copies. Claude Code plugin: `/unbox-skills:unbox`. Other hosts use their installer
and selector or natural language.

## Data and graph script

Resolve a user-configured output repository or the runtime contract's default;
never write profiles or graph data into the installed plugin.

```bash
python3 scripts/graph_sync.py --root /path/to/unbox-output --dry-run
python3 scripts/graph_sync.py --root /path/to/unbox-output
python3 tests/test_graph_sync.py
```

`--root` is now required; migrate old no-argument invocations to the actual data
directory. Preview is read-only. The script preserves existing manual nodes and
metadata, refuses partial writes after extraction errors, and atomically replaces
graph.json on success. It no longer infers couples from an overview heading or
collaboration from an unclassified mention. Extracted relationships are labeled
profile-derived candidates, not independently verified evidence.

Existing profiles, overviews and graph schemas remain supported. Identity
collisions, changed relationships and source conflicts require evidence review;
text extraction is not full entity resolution. Wiki compilation remains selective,
keeps original source provenance, and does not auto-commit.
