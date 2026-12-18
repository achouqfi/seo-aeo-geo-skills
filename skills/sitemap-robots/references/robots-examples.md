# robots.txt examples

These are starting points. Which crawlers to allow is the site owner's decision; confirm current user-agent names in each operator's documentation before deploying.

## Allow everything and point to the sitemap

```text
User-agent: *
Allow: /

Sitemap: https://example.com/sitemap.xml
```

## Keep crawlers out of endless or private URL spaces

```text
User-agent: *
Disallow: /search
Disallow: /cart
Disallow: /*?sort=
Disallow: /*?sessionid=

Sitemap: https://example.com/sitemap.xml
```

`*` matches any run of characters and `$` matches the end of the URL. Disallowing a path stops crawling but does not remove URLs that are already indexed; use `noindex` on crawlable pages for that.

## Allow search crawlers, opt out of model training

```text
# Search and answer engines
User-agent: Googlebot
User-agent: Bingbot
User-agent: OAI-SearchBot
User-agent: Claude-SearchBot
User-agent: PerplexityBot
User-agent: Applebot
Allow: /

# Training crawlers and tokens
User-agent: GPTBot
User-agent: ClaudeBot
User-agent: CCBot
User-agent: Google-Extended
User-agent: Applebot-Extended
Disallow: /

User-agent: *
Allow: /

Sitemap: https://example.com/sitemap.xml
```

Notes:

- `Google-Extended` and `Applebot-Extended` are control tokens, not separate crawlers. Blocking `Google-Extended` does not affect Google Search.
- User-triggered fetchers such as `ChatGPT-User` and `Perplexity-User` may not follow robots.txt, because a person asked for the page.
- Check CDN or firewall bot settings too: they can block crawlers that robots.txt allows.
