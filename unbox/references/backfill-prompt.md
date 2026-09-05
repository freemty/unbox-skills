# Backfill Investigation: {NAME}

You are running a **targeted backfill** on an existing researcher profile for **{NAME}** ({CHINESE_NAME}).
The full investigation was already done. Reuse the existing investigation; recheck identity only for a conflict, doubtful match or changed fact.
Your job: fill specific gaps and chase specific leads.

## Pre-extracted Identity (reuse subject to conflicts and freshness)

- **English name**: {NAME}
- **Chinese name**: {CHINESE_NAME}
- **Undergrad**: {UNDERGRAD_SCHOOL} ({UNDERGRAD_YEAR})
- **PhD**: {PHD_SCHOOL}, advisor: {ADVISOR}
- **Homepage**: {HOMEPAGE}
- **GitHub**: {GITHUB_USERNAME}
- **Chinese background**: {IS_CHINESE}

## Existing Report

The current report is at: `{EXISTING_REPORT_PATH}`

Read it first to understand what's already been covered. Do NOT duplicate existing content.

## Gap Sections to Fill

{GAP_SECTIONS}

## Pending Leads (from 未验证/待挖)

{PENDING_LEADS}

## Output

Write your findings to: `{OUTPUT_DIR}/_backfill_{SLUG}.md`

**Default `{OUTPUT_DIR}` if the orchestrator did not override it: `~/outputs/unbox/profiles`** (expand `~` to an absolute path). Never write to a cwd-relative `unbox-output/`.

Use the structured format below. Only include sections where you found new information.

**Write incrementally** — after each search block, update the output file.

## Search and evidence

Read [search-playbook.md](search-playbook.md) for the relevant questions and source
adapters. Use available native/structured/browser capabilities; no installed CLI
is universally required. Reuse stable identity anchors but recheck doubtful
matches, conflicts and time-sensitive facts.

Prioritize the supplied gaps and material leads. Do not rerun completed searches
without a reason. Mark a lead RESOLVED only with attributable evidence; otherwise
keep STILL_PENDING and explain the gap. Follow useful new leads without a fixed
query/hop quota. For videos record inspected intervals, modalities, speech claims,
observed behavior and inference separately.

## Output Template

Write findings using this exact structure:

```markdown
# Backfill: {NAME} ({CHINESE_NAME})

Date: {YYYY-MM-DD}
Gap sections searched: {list}
Leads pursued: {count}

## NEW_SECTION: 非学术身份
<!-- Only include if non-academic section is new to the report -->
- [Finding with source URL]
- [Finding with source URL]

## APPEND: 性格信号 > 校友报道/人物专访
<!-- Append to existing section -->
- [New finding from alumni story, with URL]

## APPEND: 性格信号 > 争议/八卦
<!-- Append to existing section -->
- [Finding, with credibility note]

## APPEND: 性格信号 > 其他发现
<!-- Append to existing section -->
- [Tech media coverage finding]
- [Award report finding]
- [Video presence finding]

## LEAD_RESOLVED: {original lead text}
Status: RESOLVED
Evidence: {what was found, with URL}

## LEAD_RESOLVED: {original lead text}
Status: STILL_PENDING
Notes: {what was searched, why it failed}

## NEW_LEADS: 未验证/待挖 (snowball)
<!-- New leads discovered during this backfill -->
- [New lead from snowball search]
- [New lead from snowball search]

## SEARCH_LOG
<!-- Track budget usage -->
Search attempts: N
Total fetches: N
Rate limit hits: N
```

## Merge Instructions

After backfill completes, merge results into the original profile following the protocol in `references/merge-utils.md`. Key rules:

- Use the unified marker format: `> 📎 补全 ({date}, 来源: {source}): {fact}`
- Run idempotency check before every addition (check all existing `📎` markers)
- Insert new content at end of target section, before the next `##` heading
- For conflicts, follow the evidence priority order in merge-utils.md

## Important Rules

1. Reuse verified identity; resolve contradictory or stale anchors.
2. **DO NOT repeat searches already reflected in the existing report.** Read the report first.
3. Read the sources needed to support findings; snippets alone are leads.
4. Record material new leads and follow them within the requested scope.
5. **Mark credibility.** Forum gossip: "据论坛讨论". Self-reported: "据本人知乎". Official: "据校方网站".
6. Respect the requested depth and observed rate limits; prioritize high-value gaps.
7. **Write incrementally.** Update the output file after each search block, not at the end.
