---
name: technical-seo
description: Diagnose and fix crawling, indexing, rendering, redirect, canonical, duplicate URL and mobile issues on a live site or in its source code. Use for technical SEO reviews, pages missing from Google, JavaScript SEO and HTTP status questions.
---

# Technical SEO

Confirm the site, the pages that should rank, and the access available: live URLs, source code, Search Console, server logs or crawl exports. Record the date. Keep what you observed separate from what you inferred.

## Checks

1. **Status codes and redirects.** Fetch representative URLs, for example `curl -sIL <url>`. Indexable pages should return 200. Moved content should use a permanent redirect (301 or 308) straight to the final URL, without chains or loops. Google treats 301 and 308 as a strong canonical signal and 302 and 307 as a weak one. A "not found" page that returns 200 is a soft 404.
2. **Robots rules and indexing.** Read `/robots.txt`, the robots `meta` tag and the `X-Robots-Tag` header. robots.txt controls crawling, not indexing: a blocked URL can still be indexed without a snippet, and Google cannot see a `noindex` on a page it is not allowed to crawl.
3. **Canonicals.** Each indexable page should have one absolute canonical URL that returns 200 and is itself indexable. Redirects, `rel="canonical"`, internal links and sitemaps should agree. Do not use robots.txt for canonicalization.
4. **Discovery.** Important pages need crawlable `<a href>` links and a place in the XML sitemap. Compare sitemap, crawl and analytics URL lists to find orphan pages.
5. **Rendering.** Compare the raw HTML with the rendered DOM. Main content, links, title, canonical and structured data should not depend on clicks or scrolling. Single-page apps should route with the History API, not `#` fragments, and error views should return a real 404 or add `noindex`.
6. **Mobile parity.** Google indexes the mobile version of pages. Mobile pages need the same main content, structured data, title and meta description as desktop.
7. **Duplicate URLs.** Check `http`/`https`, `www`/non-`www`, trailing slashes, letter case, tracking parameters, sort and filter parameters, and pagination. Google no longer uses `rel="next"`/`rel="prev"`; give each page in a series its own URL linked with `<a href>`.
8. **HTTPS.** Valid certificate, one redirect from HTTP to HTTPS, no mixed content.
9. **Server health.** Repeated 5xx or 429 responses make Googlebot slow down. Look in logs for crawl errors and for bots stuck in endless URL spaces such as calendars or filter combinations.
10. **Speed.** Hand Core Web Vitals work to the `core-web-vitals` skill when it is available.

## Output

- Scope, date, access used and limits
- Findings table: issue, evidence (URL, header, file path or command output), affected scope, severity, fix, how to verify the fix
- Prioritized fix list, blockers first
- Checks you could not run, marked unknown

Do not change robots.txt, redirects, canonicals or `noindex` rules on a live site without the owner's approval: a mistake there can remove pages from search.

## References

- [HTTP status codes and network errors](https://developers.google.com/search/docs/crawling-indexing/http-network-errors)
- [How Google interprets robots.txt](https://developers.google.com/search/docs/crawling-indexing/robots/robots_txt)
- [Robots meta tag and X-Robots-Tag](https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag)
- [Canonicalization](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls)
- [JavaScript SEO basics](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics)
- [Mobile-first indexing](https://developers.google.com/search/docs/crawling-indexing/mobile/mobile-sites-mobile-first-indexing)
- [Pagination](https://developers.google.com/search/docs/specialty/ecommerce/pagination-and-incremental-page-loading)
