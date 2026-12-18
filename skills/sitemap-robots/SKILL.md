---
name: sitemap-robots
description: Generate, review and fix XML sitemaps, sitemap indexes, image sitemaps and robots.txt rules for search and AI crawlers. Use for crawl control, sitemap errors in Search Console and planned robots.txt changes.
---

# Sitemaps and robots.txt

## XML sitemaps

- One sitemap holds at most 50,000 URLs or 50 MB uncompressed. Split larger sets and list the files in a sitemap index.
- Use fully qualified absolute URLs on the same host as the sitemap.
- List only canonical, indexable URLs that return 200. Leave out redirects, `noindex` pages, error pages and parameter duplicates.
- Set `<lastmod>` only to the real date the content last changed significantly. Google uses it only when it is consistently accurate, and ignores `<priority>` and `<changefreq>`.
- Generate sitemaps from the same source as the pages (CMS, router or build step) so they stay current. Check the framework's documentation for its sitemap feature.
- Reference the sitemap in robots.txt with a `Sitemap:` line and submit it in Search Console and Bing Webmaster Tools.

## robots.txt

- It lives at the root of each host (`https://example.com/robots.txt`). Every subdomain and protocol has its own file.
- It controls crawling, not indexing. To keep a page out of results, allow crawling and use `noindex`.
- Google reads up to 500 KiB, usually caches the file for up to 24 hours, and applies the group with the most specific matching `User-agent`.
- If robots.txt returns a 4xx error other than 429, Google crawls as if no file exists. A 5xx or 429 makes Google stop crawling for a while and fall back to a cached copy.
- Do not block CSS, JavaScript or images that pages need to render.
- Each crawler follows its own operator's rules. Check current documentation before writing rules for a bot, and separate search crawlers from training crawlers.

See [robots.txt examples](references/robots-examples.md).

## Workflow

1. Fetch the live robots.txt and sitemaps and note their status codes.
2. Compare sitemap URLs with a crawl or URL export: find non-200, non-canonical and `noindex` entries, and important pages that are missing.
3. Test each rule against sample URLs for each user agent that matters.
4. Propose the corrected files with a short explanation per change.

Changes to robots.txt can remove a site from search or AI tools. Show the diff and get the owner's approval before deploying, and record which bots the owner chose to allow or block.

## References

- [Build and submit a sitemap](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap)
- [How Google interprets robots.txt](https://developers.google.com/search/docs/crawling-indexing/robots/robots_txt)
- [Introduction to robots.txt](https://developers.google.com/search/docs/crawling-indexing/robots/intro)
- [Block indexing with noindex](https://developers.google.com/search/docs/crawling-indexing/block-indexing)
- [OpenAI crawlers](https://developers.openai.com/api/docs/bots)
- [Anthropic crawlers](https://support.claude.com/en/articles/8896518)
