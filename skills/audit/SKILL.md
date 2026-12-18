---
name: audit
description: Audit a website or project for technical SEO, AEO and GEO issues. Use when asked to find and prioritize search visibility problems before making changes.
---

# Evidence-based SEO, AEO and GEO audit

Audit the website or project named by the user. If they provide no URL, inspect the current project and identify its public site URL from project configuration or documentation when possible. Ask for the URL only when it cannot be determined and live-page review is needed.

This is the short project command for actionable findings. Do not invent an overall score. For a rubric-based audit, use `seo-aeo-geo-audit` when that skill is available and follow its checklist.

## Workflow

1. Establish scope: site or pages, target audience, market, and available evidence. State the date and distinguish live checks from repository inspection.
2. Inspect the relevant source files and representative live pages when access is available. Check indexability, robots directives, sitemap and canonical handling, page titles and headings, internal links, mobile rendering, structured data, content usefulness, and AI crawler access where relevant.
3. Run existing project checks that directly apply. Do not install dependencies, change files, or access private analytics unless the user authorizes it.
4. Support each finding with a URL, file path, command output, or other observable evidence. Mark unverified items unknown and label small samples; do not present a sample as a sitewide result.
5. Prioritize by severity, affected scope, impact, confidence, effort, and dependencies. Avoid guarantees about rankings, rich results, or AI citations.

## Output

Return:

- Scope, date and limitations
- Short executive summary
- Findings with severity, evidence, affected URLs or files, impact, and a practical fix
- A prioritized action list with effort and dependencies
- Checks that need Search Console, analytics, crawling, or user-provided access

Severity: **Critical** means a confirmed issue blocks crawling or indexing broadly; **High** means a confirmed issue materially harms important pages; **Medium** means a meaningful improvement; **Low** means a minor opportunity. Use **Unknown** when evidence is insufficient. Do not assign numeric scores unless a defined rubric and enough evidence are available.

## Go deeper with specialist skills

When one of these skills is installed and an area needs more depth, follow it for that area:

| Area | Skill |
| --- | --- |
| Crawling, indexing, redirects, canonicals, rendering | `technical-seo` |
| LCP, INP and CLS | `core-web-vitals` |
| A single page's title, content and links | `on-page-seo` |
| Head metadata and social previews | `meta-tags` |
| Sitemaps and robots.txt | `sitemap-robots` |
| Structured data | `schema-jsonld-generator` |
| Images | `image-seo` |
| Internal links and orphan pages | `internal-linking` |
| AI search crawlers and citations | `ai-search-visibility` |
| Search Console exports | `search-console-analysis` |
| Local, ecommerce, international or programmatic sites | `local-seo`, `ecommerce-seo`, `international-seo`, `programmatic-seo` |
| Backlinks | `backlink-review` |

Do not edit or publish changes during an audit. Use `/improve` (Claude Code) or `$improve` (Codex) when the user wants implementation, and `/report` or `$report` for a stakeholder report.
