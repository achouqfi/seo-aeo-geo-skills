# SEO AEO GEO Skills

[![Validate repository](https://github.com/achouqfi/seo-aeo-geo-skills/actions/workflows/validate.yml/badge.svg)](https://github.com/achouqfi/seo-aeo-geo-skills/actions/workflows/validate.yml)

27 open-source agent skills for **SEO**, **answer engine optimization (AEO)** and **generative engine optimization (GEO)**: technical audits, Core Web Vitals, metadata, structured data, content, local, ecommerce, international and AI search visibility. They work in Claude Code, Codex and other agents that support [Agent Skills](https://agentskills.io/specification).

[Install](#install) · [Use](#use) · [Skills](#skills) · [Contribute](CONTRIBUTING.md) · [MIT license](LICENSE)

## Install

### One command, any agent

Needs Node.js 22.20 or newer.

```sh
npx skills add achouqfi/seo-aeo-geo-skills
```

It asks which skills and agents to set up. To install every skill for Claude Code and Codex without questions:

```sh
npx skills add achouqfi/seo-aeo-geo-skills -a claude-code -a codex --skill '*' -y
```

Add `-g` to install for your user account instead of the current project. Run `npx skills update` later to get new versions.

### Claude Code plugin

In a Claude Code session:

```text
/plugin marketplace add achouqfi/seo-aeo-geo-skills
/plugin install seo-aeo-geo-skills@seo-aeo-geo-skills
```

Plugin skills are namespaced, for example `/seo-aeo-geo-skills:audit`.

### Without Node.js

Needs Python 3.9 or newer.

```sh
git clone https://github.com/achouqfi/seo-aeo-geo-skills.git
python3 seo-aeo-geo-skills/install.py --global
```

This installs every skill for Claude Code (`~/.claude/skills`) and Codex (`~/.agents/skills`). To install into one project instead, give its folder: `python3 seo-aeo-geo-skills/install.py ~/code/my-site`.

| Option | Effect |
| --- | --- |
| `--agent claude` or `--agent codex` | Install for one agent only |
| `--skill audit --skill local-seo` | Install only the named skills |
| `--list` | Show every skill and what it does |
| `--force` | Replace installed copies, for example after `git pull` |
| `--uninstall` | Remove the selected skills |

Restart your agent if new skills don't appear.

## Use

Ask in plain language, such as "why isn't this page indexed?", and the agent picks the matching skill from its description. You can also call a skill by name:

| Task | Claude Code | Codex |
| --- | --- | --- |
| Find and prioritize issues | `/audit https://example.com` | `$audit https://example.com` |
| Fix issues in your project | `/improve` | `$improve` |
| Write a stakeholder report | `/report` | `$report` |
| Any other skill | `/technical-seo`, `/local-seo` … | `$technical-seo`, `$local-seo` … |

Example prompts:

- Audit `https://example.com` for indexing blockers, with evidence and prioritized fixes.
- Our product pages fail LCP on mobile. Find the cause in this Next.js project and fix it.
- Analyze this Search Console export and list the pages closest to page one.
- Add hreflang for our French and German pages and check the return links.
- Which AI crawlers can reach our site, and should we block any of them?
- Plan the redirect map for moving the blog from `/news/` to `/blog/`.

## Skills

### Start here

| Skill | What it does |
| --- | --- |
| [audit](skills/audit/SKILL.md) | `/audit`: finds and prioritizes SEO, AEO and GEO issues with evidence |
| [improve](skills/improve/SKILL.md) | `/improve`: implements requested fixes in your project |
| [report](skills/report/SKILL.md) | `/report`: turns findings into a clear stakeholder report |
| [seo-strategy](skills/seo-strategy/SKILL.md) | Builds a prioritized roadmap from goals, site type and data |
| [seo-aeo-geo-audit](skills/seo-aeo-geo-audit/SKILL.md) | Runs a full checklist audit with a scoped score and coverage |

### Technical SEO

| Skill | What it does |
| --- | --- |
| [technical-seo](skills/technical-seo/SKILL.md) | Crawling, indexing, rendering, redirects, canonicals, duplicate URLs and mobile parity |
| [core-web-vitals](skills/core-web-vitals/SKILL.md) | Diagnoses and fixes LCP, INP and CLS, field data first |
| [sitemap-robots](skills/sitemap-robots/SKILL.md) | XML sitemaps and robots.txt rules for search and AI crawlers |
| [site-migration](skills/site-migration/SKILL.md) | Redirect maps and checks for domain, URL and platform moves |

### Pages and content

| Skill | What it does |
| --- | --- |
| [on-page-seo](skills/on-page-seo/SKILL.md) | Reviews one page's title, description, headings, content and links |
| [meta-tags](skills/meta-tags/SKILL.md) | Head metadata and social previews, in HTML or your framework |
| [content-brief](skills/content-brief/SKILL.md) | Writer-ready brief: intent, angle, outline, sources and links |
| [content-audit](skills/content-audit/SKILL.md) | Keep, update, merge, redirect or remove decisions for existing pages |
| [internal-linking](skills/internal-linking/SKILL.md) | Orphan pages, click depth, anchors and a contextual link plan |
| [image-seo](skills/image-seo/SKILL.md) | Alt text, formats, responsive images, lazy loading and image sitemaps |

### Research and data

| Skill | What it does |
| --- | --- |
| [keyword-research](skills/keyword-research/SKILL.md) | Groups and prioritizes queries by intent, without invented volumes |
| [topic-cluster-planner](skills/topic-cluster-planner/SKILL.md) | Pillar and supporting page maps with intent and internal links |
| [competitor-analysis](skills/competitor-analysis/SKILL.md) | Content, format and technical gaps against ranking sites |
| [search-console-analysis](skills/search-console-analysis/SKILL.md) | Quick wins, low CTR, declines and indexing issues from Search Console, with a CSV script |

### Structured data

| Skill | What it does |
| --- | --- |
| [schema-jsonld-generator](skills/schema-jsonld-generator/SKILL.md) | JSON-LD for Organization, WebSite, Article, BreadcrumbList, Product, LocalBusiness and FAQPage |

### AI search (AEO and GEO)

| Skill | What it does |
| --- | --- |
| [ai-search-visibility](skills/ai-search-visibility/SKILL.md) | Access and readiness for Google AI features, ChatGPT search, Perplexity and Claude |
| [content-aeo-geo-optimizer](skills/content-aeo-geo-optimizer/SKILL.md) | Answer-first drafts and revisions with source checks |

### Site types

| Skill | What it does |
| --- | --- |
| [local-seo](skills/local-seo/SKILL.md) | Business Profile, location pages, consistent business details and reviews |
| [ecommerce-seo](skills/ecommerce-seo/SKILL.md) | Product and category pages, faceted navigation and merchant listings |
| [international-seo](skills/international-seo/SKILL.md) | URL structure, hreflang and localization |
| [programmatic-seo](skills/programmatic-seo/SKILL.md) | Data-driven pages at scale with quality gates |

### Links

| Skill | What it does |
| --- | --- |
| [backlink-review](skills/backlink-review/SKILL.md) | Backlink exports, link reclamation, disavow decisions and ethical link earning |

## How the skills work

- **Evidence first.** Findings point to a URL, file, header or data row. Anything not checked is marked unknown.
- **Official sources.** Platform rules link to Google, OpenAI, Anthropic, Perplexity, Apple and Schema.org documentation, last checked on 2026-12-18.
- **No made-up numbers.** Skills never invent search volumes, scores, traffic, reviews or citations.
- **You approve changes.** Skills do not publish, deploy, or change robots.txt, redirects or crawler access without your approval.
- **No guarantees.** Rankings, rich results and AI citations are never promised.

## Repository layout

```text
skills/          One folder per skill: SKILL.md plus optional references, assets and scripts
install.py       Installer for Claude Code and Codex without Node.js
.claude-plugin/  Claude Code plugin and marketplace manifests
tests/           Offline checks, run in GitHub Actions
docs/            Maintainer guides
```

## Development

```sh
python3 -m unittest discover -s tests -v
claude plugin validate .
```

See [CONTRIBUTING.md](CONTRIBUTING.md) to add or change a skill. Maintainers can find repository settings in [docs/github-settings.md](docs/github-settings.md).

## License

[MIT](LICENSE)
