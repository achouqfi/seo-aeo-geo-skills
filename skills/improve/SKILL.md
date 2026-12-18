---
name: improve
description: Implement requested SEO, AEO or GEO improvements in the current project. Use when asked to fix audit findings, strengthen pages, or improve search and answer visibility.
---

# Improve SEO, AEO and GEO

Improve the current project based on the user's requested issue, an existing audit, or an identified opportunity. Keep edits within the requested scope and preserve the site's voice, product behavior, and framework conventions.

## Workflow

1. Inspect the relevant pages, source files, repository guidance, and existing tests before editing. If no finding is specified, identify a small set of evidence-based opportunities and start with the highest-impact, lowest-risk improvement.
2. Confirm requirements from current official documentation when a platform, crawler, or search feature requirement may have changed. Prefer primary documentation and link it in the summary.
3. Implement the change in the appropriate source of truth. Common work includes metadata, canonical and robots directives, internal links, semantic headings, useful page content, structured data that matches visible content, and crawler-access configuration.
4. Keep factual claims, organization details, product data, and citations grounded in project sources or user-provided information. Do not add unsupported schema fields or keyword-stuffed copy.
5. Run the most relevant existing checks and report the result. Do not add tests unless requested. If a test or required check cannot run, state why.
6. Report the files changed, what improved, how it was verified, and remaining limits. Ask before deploying, publishing, or making externally visible changes.

For specialist fixes, follow the matching skill when it is installed: `technical-seo`, `core-web-vitals`, `meta-tags`, `sitemap-robots`, `schema-jsonld-generator`, `image-seo`, `internal-linking`, `on-page-seo`, `content-aeo-geo-optimizer`, `ai-search-visibility`, `international-seo`, `local-seo` or `ecommerce-seo`.

Do not promise rankings, rich results, or AI citations. For a findings-only review without edits, use `/audit` in Claude Code or `$audit` in Codex.
