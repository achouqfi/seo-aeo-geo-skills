---
name: meta-tags
description: Write and implement HTML head metadata (title, meta description, canonical, robots, viewport, language, hreflang, Open Graph and social cards) in plain HTML or frameworks such as Next.js, Nuxt, Astro and WordPress. Use when adding, fixing or auditing page metadata.
---

# Meta tags

Find where the project sets the document head: a layout template, a framework metadata API, a CMS theme or an SEO plugin. Change metadata there, once, instead of patching individual pages. Check the framework's documentation for the version in the project before using its API.

## Tags to get right

| Tag | Rule |
| --- | --- |
| `<html lang>` | Language of the page, for example `en` or `fr-CA`. |
| `<meta charset>` and `viewport` | `utf-8` and `width=device-width, initial-scale=1`. |
| `<title>` | Unique per page, descriptive, main topic first. No fixed length limit, but long titles are shortened in results. |
| `meta name="description"` | Unique, accurate summary. No length limit; snippets are cut to fit the device. |
| `link rel="canonical"` | One absolute URL per page, pointing at the indexable version. |
| `meta name="robots"` | Only when needed, for example `noindex` on internal search results. Omit it on normal pages; indexing is the default. |
| `link rel="alternate" hreflang` | Only for translated or regional versions. See the `international-seo` skill. |
| Open Graph | `og:title`, `og:type`, `og:image` and `og:url` are required by the protocol; add `og:description` and `og:site_name` when useful. |
| Social cards | Add `twitter:card` if the site wants X card previews; check X's current documentation for card types. |

Google ignores the `keywords` meta tag, so do not add it. Generate titles, descriptions, canonicals and Open Graph URLs from the same page data so they stay consistent.

Use the [head template](references/head-template.md) for a full example and framework notes.

## Workflow

1. Inventory current metadata on representative templates: home, category or listing, detail, article, and utility pages.
2. Flag missing, duplicated, empty, truncated or mismatched values, and canonicals or `og:url` values that point at the wrong host or protocol.
3. Implement fixes at the template or metadata API level. Keep text grounded in page content.
4. Render the built page and confirm the final HTML contains each tag once, with absolute URLs where required.

## Output

Changed files, before and after values for a sample of pages, and how you verified the rendered HTML.

## References

- [Meta tags Google supports](https://developers.google.com/search/docs/crawling-indexing/special-tags)
- [Title links](https://developers.google.com/search/docs/appearance/title-link)
- [Snippets and meta descriptions](https://developers.google.com/search/docs/appearance/snippet)
- [Robots meta tag](https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag)
- [The Open Graph protocol](https://ogp.me/)
