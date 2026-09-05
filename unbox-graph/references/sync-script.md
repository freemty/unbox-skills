# Sync interface

Use the bundled `../../scripts/graph_sync.py` from the plugin root, not a copied
historical implementation. Resolve the installed plugin path.

```bash
python3 <plugin-root>/scripts/graph_sync.py --root <unbox-output-root> --dry-run
python3 <plugin-root>/scripts/graph_sync.py --root <unbox-output-root>
```

The data root contains profiles/, overviews/ and graph.json. A missing profiles
directory is an error. Dry-run prints the proposed graph to stdout and makes no
writes. Apply retains the existing JSON fields/schema and manual nodes, merges
candidate relationships and sorts deterministically. Read parse diagnostics;
do not treat name/relationship heuristics as verified source claims.

The parser handles common bullets, tables, trees and lineage headings. Same-name
collisions, inferred mentorship, and missing source locators require review.
Personal-relationship edges are not inferred from overview headings. Existing
legacy edges are retained for separate evidence review, not silently removed.
