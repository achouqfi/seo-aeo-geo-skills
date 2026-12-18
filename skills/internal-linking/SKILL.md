---
name: internal-linking
description: Audit and improve internal links, including orphan pages, click depth, anchor text, broken and redirected links, and contextual links that point to priority pages. Use for internal linking plans, site architecture and hub page work.
---

# Internal linking

Internal links help people and crawlers find pages and understand how they relate. Google discovers links only from `<a>` elements with an `href`.

## Workflow

1. **Collect links.** Crawl the site, or parse the built HTML, templates or CMS export. Record source URL, target URL, anchor text, link location (navigation, body, footer) and status of the target.
2. **Find problems.**
   - Orphan pages: in the sitemap or analytics but with no internal links.
   - Deep pages: important pages many clicks from the home page. Treat any depth threshold as a heuristic and say so.
   - Broken links and links that pass through redirects; point them at the final URL.
   - Generic anchors such as "click here" or "read more" where a descriptive anchor would help.
   - Links built with JavaScript handlers or without `href`.
   - `rel="nofollow"` on internal links, which usually does more harm than good.
3. **Pick priority pages.** Use business value and the available search data, not guesses.
4. **Propose links.** For each priority page, find related pages that should link to it and write a natural anchor that describes the target. Add hub or category pages and breadcrumbs where the structure needs them.
5. **Avoid overdoing it.** Add links where they help the reader. Do not stuff footers or repeat the same exact-match anchor everywhere.

## Output

- Issues table: type, source, target, evidence, fix
- Link plan table: source page, target page, suggested anchor, where in the content, reason
- Structural recommendations for navigation, hubs and breadcrumbs

Edit content only when asked, and keep the site's voice.

## References

- [SEO starter guide: links](https://developers.google.com/search/docs/fundamentals/seo-starter-guide)
- [JavaScript SEO basics: crawlable links](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics)
- [Qualify outbound links](https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links)
