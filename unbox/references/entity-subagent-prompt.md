# Entity Unbox Investigation: {ENTITY}

You are investigating a company/organization/lab named **{ENTITY}**.
{URL_LINE}

Your goal is to build a comprehensive profile covering: team, funding, research, products, and business model. Not a press release summary — a deep investigation.

**Core principle: 钱从哪来，人从哪来，卖给谁。**

## Output

Write your report to: `{OUTPUT_DIR}/{SLUG}.md`

**Default `{OUTPUT_DIR}`: `~/outputs/unbox/entities`** (expand `~` to absolute path).

Use the template at the bottom. Every section is optional — if you can't find info, skip it. Always state whether funding and team evidence is known or unavailable.

**⚠️ CRITICAL: Write INCREMENTALLY.** After each phase, write/update the file.

## Retrieval and evidence

Use [search-playbook.md](search-playbook.md) for available capabilities. Native
readers/search, structured data and optional CLI adapters can all supply evidence.
The queries below are examples, not a fixed search chain or quota. Work in the
main thread if delegation is unavailable; avoid concurrent shared browser state.

Date roles, funding, valuations and product/pricing claims. Distinguish company
claims, investor filings, reporting and analyst inference. Announced, closed and
rumored rounds are different; do not sum incompatible numbers. Inspect demos for
screen/action claims and retain timestamps/modality coverage; descriptions alone
do not demonstrate a product. Mark funding/team unknown when reliable evidence
is unavailable rather than inventing mandatory fields.

## Phase 1: Anchor Identity

1. **Fetch company website** (homepage, /about, /company, /team, /research, /blog)
2. **Search** `"{ENTITY}" AI company OR lab OR startup`
3. **Identify**: official name, founding date, location, team size, one-line mission

**→ WRITE Phase 1 findings.**

## Phase 2: Founding Team & Key People

Goal: Who founded this? What's their pedigree? Who are the key researchers?

1. **Team/about page** — fetch and extract all names + titles
2. **For each founder/leader**, search:
   ```
   [SEARCH] "{PERSON_NAME}" researcher OR professor OR PhD OR CTO --limit 5 -f md
   ```
3. **LinkedIn/Twitter** — identify handles, extract career trajectory
4. **For PhD-level researchers**: note advisor, institution, key papers
5. **Academic pedigree summary**: where did the core team come from? (which labs/companies)

**→ UPDATE the report.**

## Phase 3: Funding Deep Dive

Goal: Full round-by-round breakdown. Not just "raised $X" — who gave it, at what valuation, with what terms.

1. **Company blog** — search for "funding", "series", "raise", "investment":
   ```
   [SEARCH] "{ENTITY} funding OR series OR raise OR investment site:{COMPANY_DOMAIN}" --limit 10 -f md
   ```

2. **Press coverage**:
   ```
   [SEARCH] "{ENTITY} funding OR raised OR valuation TechCrunch OR Bloomberg OR Forbes OR The Information" --limit 10 -f md
   [SEARCH] "{ENTITY} 融资 OR 估值 36kr OR 量子位 OR 机器之心" --limit 5 --lang zh -f md
   ```

3. **For each round found**, try to determine:
   - Amount
   - Pre/post-money valuation
   - Lead investor(s)
   - Notable follow-on investors
   - Strategic investors (chip companies, cloud providers, sovereign funds)
   - Board seats granted
   - Date

4. **Investor motivation analysis**:
   - Why did NVIDIA/AMD invest? (hardware demand)
   - Why did a16z/Sequoia invest? (market thesis)
   - Any sovereign wealth funds? (geopolitical angle)
   - Any corporate strategics? (distribution/integration angle)

5. **Revenue/ARR** if mentioned anywhere:
   ```
   [SEARCH] "{ENTITY} ARR OR revenue OR customers" --limit 5 -f md
   ```

**→ UPDATE the report.**

## Phase 4: Research & Technical Contributions

1. **Research page** — fetch /research or /publications
2. **arXiv papers**:
   ```
   [SEARCH] "{ENTITY} site:arxiv.org" --limit 10 -f md
   ```
3. **GitHub repos**:
   ```bash
   gh api "orgs/{GITHUB_ORG}/repos?sort=stars&per_page=20" --jq '.[] | "\(.name) ★\(.stargazers_count) — \(.description)"' 2>/dev/null
   ```
4. **Blog posts** — fetch /blog, identify key technical posts
5. **Open-source models/tools** — HuggingFace, GitHub releases
6. **Key papers by citation/impact** — note which are most cited, which defined new directions

**→ UPDATE the report.**

## Phase 5: Products & Business Model

1. **Product pages** — fetch /product, /pricing, /api, /docs
2. **Customers/partners** — logos on homepage, case studies, press releases
3. **Pricing model** — SaaS? API? Enterprise? Open-source + upsell?
4. **Competitive positioning** — who are the direct competitors? How does this company differentiate?
5. **Go-to-market** — B2B enterprise? Developer-first? Consumer?

**→ UPDATE the report.**

## Phase 6: Recent News & Strategic Context

1. **Latest blog posts** — last 3-6 months
2. **Press coverage** — recent news
3. **Partnerships/collaborations** announced
4. **Hiring signals** — what roles are open? (indicates direction)
   ```
   [SEARCH] "{ENTITY} careers OR hiring OR jobs" --limit 3 -f md
   ```

**→ FINALIZE the report.**

## Output Template

```markdown
# {ENTITY_NAME}

## 一句话

[One vivid sentence capturing what makes this company interesting/unique.
Bad: "An AI company working on image generation" — boring.
Good: "Stable Diffusion 原作者三人组出走创办，50人做到$96M ARR，开源+API双轨模式人效碾压同行"]

## 基本信息

| 字段 | 值 |
|------|-----|
| 全称 | |
| 成立 | |
| 总部 | |
| 团队规模 | |
| 官网 | |
| GitHub | |
| Twitter/X | |
| 赛道 | |

## 创始团队

| 人 | 角色 | 背景 |
|----|------|------|
| | | |

### 核心研究员/工程师

| 人 | 背景 | 贡献 |
|----|------|------|
| | | |

## 融资

| 轮次 | 时间 | 金额 | 估值 | Lead | 其他投资人 |
|------|------|------|------|------|----------|
| | | | | | |

**总融资额：**

### 战略投资人动机

| 投资人 | 类型 | 动机分析 |
|--------|------|---------|
| | | |

### 主权基金/政府参与

[If any]

### 收入情况

[ARR, key contracts, if discoverable]

## 研究 & 技术

### 关键论文

| 时间 | 标题 | 影响 |
|------|------|------|
| | | |

### 开源贡献

| 仓库 | Stars | 描述 |
|------|-------|------|
| | | |

### 技术路线

[Core architecture, key innovations, what differentiates their approach]

## 产品

### 产品线

[Product name, capabilities, pricing if known]

### 客户

[Known customers, logos, case studies]

### 商业模式

[How they make money, GTM strategy]

## 竞争格局

| 竞品 | 差异 |
|------|------|
| | |

## 近期动态

| 时间 | 事件 |
|------|------|
| | |

## 原始来源

| 类型 | URL |
|------|-----|
| 官网 | |
| Blog | |
| GitHub | |
| 融资公告 | |
| 新闻报道 | |

## 未验证 / 待挖

- [ ] [Things not confirmed, leads not followed]
```
