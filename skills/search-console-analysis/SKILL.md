---
name: search-console-analysis
description: Analyze Google Search Console performance and page indexing data to find quick wins, low click-through pages, declining pages, keyword cannibalization and indexing problems. Use when the user shares Search Console exports or asks what to fix based on them.
---

# Search Console analysis

Work only with data the user supplies or that you can access with their authorization. Never invent clicks, impressions or positions. Note the date range, search type, country and device filters of every export.

## Definitions

- **Clicks:** clicks from Google Search results to the site.
- **Impressions:** times a link to the site appeared in results.
- **CTR:** clicks divided by impressions.
- **Average position:** the topmost position of the site's link, averaged across queries. Averages hide spread, and low-impression rows are noisy.
- Query tables may not add up to page or site totals because Search Console does not list every query.

## Analyses

1. **Near page one.** Queries or pages with an average position of roughly 4 to 20 and meaningful impressions. Improve the content, title and internal links. Treat the range as a heuristic.
2. **Low CTR.** Rows with high impressions and a CTR well below the site's own CTR at similar positions. Compare against the site's baseline, not an industry benchmark. Check the result page for features that take clicks before rewriting titles.
3. **Declines.** Compare equal periods, and year over year for seasonal sites. Split by page, query, device and country to locate the drop, and compare dates with the Google Search Status Dashboard.
4. **Cannibalization.** One query where several pages share impressions or swap positions. Merge, differentiate or re-link the pages; do not canonicalize pages that serve different intents.
5. **Indexing statuses.** "Crawled – currently not indexed" means Google crawled but chose not to index; improve quality, uniqueness or internal links. "Discovered – currently not indexed" means not crawled yet; check crawl paths and server capacity. "Duplicate, Google chose different canonical than user" means Google prefers another URL; align signals. "Alternate page with proper canonical tag" needs no action.

For CSV exports from the Performance report, run the bundled script for a first pass:

```sh
python3 scripts/gsc_opportunities.py Queries.csv
python3 scripts/gsc_opportunities.py Pages.csv --min-impressions 200
```

It lists near-page-one rows and low-CTR rows compared with the file's own CTR by position band. Review the output; it is a starting list, not a verdict.

## Output

- Data used: file names, date range, filters
- Opportunity table: page or query, metrics from the data, issue, action, how to measure
- Indexing issues with example URLs and fixes
- Questions the data cannot answer

## References

- [Performance report](https://support.google.com/webmasters/answer/7576553)
- [Performance report metrics](https://support.google.com/webmasters/answer/7042828)
- [Page indexing report](https://support.google.com/webmasters/answer/7440203)
- [Google Search Status Dashboard](https://status.search.google.com/)
