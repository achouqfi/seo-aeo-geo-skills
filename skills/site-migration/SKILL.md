---
name: site-migration
description: Plan, check and recover SEO during site migrations such as domain changes, HTTPS moves, URL restructures, CMS or framework rebuilds and site mergers, with redirect maps and pre- and post-launch checks. Use before, during or after any change that moves URLs.
---

# Site migration

Most migration traffic losses come from missing redirects, changed content or blocked crawling. Plan the move as a list of old URLs that each need a destination.

## Workflow

1. **Scope.** Identify the type: domain change, protocol change, URL structure change, platform rebuild, or merging sites. Note launch date, environments and who controls DNS, server and CMS.
2. **Inventory old URLs.** Combine sitemaps, a full crawl, Search Console top pages, analytics landing pages and pages with backlinks. Save the list with current titles, canonicals and status codes as the baseline.
3. **Build the redirect map.** Map each old URL to its closest equivalent new URL with a one-to-one permanent redirect (301 or 308). Avoid chains and sending everything to the home page. Pages with no equivalent can return 404 or 410.
4. **Preserve signals.** Carry over content, titles, meta descriptions, headings, structured data, hreflang, canonicals, image URLs where practical, and internal links, updated to the new final URLs.
5. **Protect staging.** Keep the staging site behind authentication rather than relying on robots.txt, and remove any staging `noindex` or `Disallow: /` at launch.
6. **Launch.** Deploy redirects server-side, publish new sitemaps, check robots.txt, and use the Search Console Change of Address tool when moving from one domain or subdomain to another. Keep both properties verified.
7. **Check after launch.** Crawl the old URL list and confirm every URL returns one hop to a 200 page. Watch Search Console indexing, crawl errors and performance, and server logs for 404s.
8. **Keep redirects** for as long as possible, generally at least one year. Expect temporary ranking changes while Google processes the move.

Use the [migration checklist](references/migration-checklist.md) to track each step.

## Output

- Migration plan with owners and dates
- Redirect map as CSV: `old_url,new_url,status,notes`
- Launch-day and post-launch check results with evidence
- Risks and rollback steps

Get the owner's approval before changing DNS, redirects or robots rules on production.

## References

- [Site moves with URL changes](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes)
- [Redirects and Google Search](https://developers.google.com/search/docs/crawling-indexing/301-redirects)
- [HTTP status codes](https://developers.google.com/search/docs/crawling-indexing/http-network-errors)
