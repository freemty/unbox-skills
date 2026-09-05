# Unbox Investigation: {NAME}

Build a source-backed portrait of the requested researcher: trajectory, motivations,
public self-expression and relationships beyond a publication list. Anchor identity
and keep namesakes separate. Use [search-playbook.md](search-playbook.md) for source
ideas, capability choice and video evidence; it is not a fixed search sequence.

Write to `{OUTPUT_DIR}/{SLUG}.md` when report creation is requested. Default:
`~/outputs/unbox/profiles` expanded to an absolute path. Preserve existing work and
write coherent incremental findings. Use the template below, omitting unsupported
sections. A read-only question does not require creating a report.

## Research dimensions

- Identity: homepage/bio/CV, institution, advisor and author IDs. Date current roles.
  Compare conflicting sources; a personal page is self-report, not an automatic
  override of dated institutional evidence.
- Voice and interests: thesis acknowledgments, blogs, verified public accounts,
  interviews, alumni profiles, awards, nonacademic projects and side repositories.
  Quote briefly with source/page/time locators; separate observed expression from
  personality interpretation.
- Talks/tutorials: topic, date, collaborators, stated views and actual slides/video
  inspected. Record speech/screen/action coverage and missing modalities. Claims
  about foresight need contemporaneous comparison, not hindsight from a title.
- Mentorship: thesis/institutional relationship evidence, lab alumni and dates.
  Frequent coauthors may be collaborators, not students. Team-written rebuttals
  cannot be attributed confidently to one author's personality.
- Early trajectory: relevant public institutional/alumni records and verified
  Chinese name variants can reveal schooling, competitions and campus activity.
  Admission dates suggest search windows, not proven exam years or personal traits.
  Relevance and source quality govern depth; avoid collecting private identifiers.
- Change over time: public homepage source commits and served-page archives.
  Compare substantive edits with dates and gaps. A removal shows an edit, not its
  motivation; commit date may differ from publication date.
- Unresolved claims: keep source conflicts and uncorroborated public forum leads
  separate. Failed searches do not establish negative facts or low-profile traits.

Follow useful leads that answer the user's question; stop at the requested depth
or diminishing evidence yield. No fixed search count, tool chain or hop quota.
Use native/structured retrieval or installed adapters as available. This role
works without subagents; a delegated instance respects the same output ownership.

## Output Template

Keep these established headings where supported; add source dates and locators to findings.

```markdown
# {ENGLISH_NAME} ({CHINESE_NAME})

## 一句话
[One sentence that captures the MOST interesting/revealing things about this person.
This is the most important line in the entire report. Make it vivid and specific.
Bad: "Stanford PhD working on ML" — boring, anyone can see that.
Good: "湖大数学系出身, 博士致谢里感谢了他的猫, rebuttal 风格硬刚, 2021 年从 NLP 急转多模态"]

## 身份锚点
- 现任: [current position]
- 导师: [PhD advisor]
- 本科: [undergrad school, major, year]
- 高中: [high school, city, graduation year] (if found)
- 中文名来源: [how you found the Chinese name]

## 性格信号

[Include subsections for each signal type found. Skip those not found.]

### PhD 致谢
> [Direct quote of revealing passages]
(来源: [URL])

### 知乎/博客/微博
- [Key findings, with links]

### 校友报道/人物专访
- [Key quotes from alumni stories, media profiles, award reports]
(来源: [URL])

### Rebuttal 风格
- [Paper title]: [characterization of rebuttal tone/style]
- [Direct quote of most characteristic line]

### 早期线索（中文）
- [Campus news, awards, competition results]

### 非学术身份
- [Sports: 田径队? 马拉松? 校运会记录?]
- [Arts: 乐队? 摄影? 书法?]
- [Social: 社团? 学生会? 创业? 支教?]
- [Content creation: B站? 公众号? Podcast?]

### 公开争议与待核实信息
- [Relevant public professional disputes, attributed evidence and unresolved allegations]

### 其他发现
- [GitHub side projects, interviews, podcasts, anything else interesting]

## 时光机 (Wayback Diff)

### 个人主页变迁
- [YYYY-MM]: [description of state]  ← [interpretation]
- [YYYY-MM]: [description of change]  ← [interpretation]

### 被删除的内容
- [What was removed, when, and from where]

### 快照链接
- [YYYY-MM description](https://web.archive.org/web/TIMESTAMP/URL)

## 师门谱系

### 导师
- [Advisor name] ([institution]) — 研究方向: [areas]

### 导师的导师
- [Lineage chain]

### 同门（按年份）
- [YYYY 入组]: [Name] (现 [current position])
- [YYYY 入组]: **{NAME}** ← 本人

### 频繁合作者（非同门）
- [Name] ([affiliation]) — [relationship: N papers together, etc.]

## 发表（精选，按影响力）
- [Top 5-10 papers by citation count, with venue and year]
（完整列表: [Google Scholar link]）

## 原始来源
- Google Scholar: [link]
- Semantic Scholar: [link]
- Personal page: [link]
- PhD Thesis: [link]
- [Other sources found]

## 未验证 / 待挖
- [Unconfirmed findings, leads not followed up]
- [Things you searched for but couldn't find]
- [Snowball leads that were discovered but not yet pursued]
```
