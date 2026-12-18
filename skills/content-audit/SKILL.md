---
name: content-audit
description: Inventory existing pages and decide whether to keep, update, merge, redirect or remove each one based on traffic, quality, overlap, links and business purpose. Use for content pruning, refresh plans, decaying traffic and cleaning up overlapping pages.
---

# Content audit

## Inputs

- URL list from the sitemap, a crawl or a CMS export
- Search Console clicks and impressions per page for a stated period
- Analytics conversions or engagement per page, if available
- Backlink counts per page from a supplied export, if available

Work with what is available and record gaps. Never invent page metrics.

## Workflow

1. **Inventory.** One row per URL with title, type, publish and update dates, word count, and the metrics above.
2. **Assess.** For each page: purpose, accuracy and freshness, depth compared with the query it targets, overlap with other pages, and whether it earns links or conversions.
3. **Decide.**
   - **Keep:** performing and accurate.
   - **Update:** useful topic, but outdated, thin or underperforming for its intent.
   - **Merge:** several pages compete for the same intent; combine into the strongest URL and redirect the others to it.
   - **Redirect:** no longer needed, but a close equivalent exists.
   - **Remove (404 or 410):** no value, no equivalent, no meaningful links or traffic.
   - **Noindex:** useful to visitors but not to searchers, such as thin utility pages.
4. **Check risk.** Before removing or merging, confirm the page has no important backlinks, conversions, legal role or internal dependencies.
5. **Plan.** Order the work by expected impact and effort, and batch updates by template or topic.

## Output

Audit table: URL, metrics with period, findings, decision, target URL for merges and redirects, priority and owner. Add a short summary of patterns, such as outdated year references or a template that produces thin pages.

Do not delete or redirect pages without the owner's approval.

## References

- [Creating helpful content](https://developers.google.com/search/docs/fundamentals/creating-helpful-content)
- [Redirects and Google Search](https://developers.google.com/search/docs/crawling-indexing/301-redirects)
- [Canonicalization](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls)
