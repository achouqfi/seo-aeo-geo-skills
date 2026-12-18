---
name: international-seo
description: Plan and fix multilingual and multi-regional SEO, covering URL structure, hreflang annotations, x-default, language selection and fully localized content. Use for hreflang errors, adding languages or countries, and international site architecture.
---

# International SEO

## URL structure

| Option | Example | Notes |
| --- | --- | --- |
| Country domains | `example.de` | Clear country signal; costly and separate to maintain |
| Subdomains | `de.example.com` | Easy to host separately |
| Subdirectories | `example.com/de/` | Low maintenance on one host |
| URL parameters | `example.com?lang=de` | Not recommended |

Choose based on the business, then keep one pattern consistently.

## hreflang rules

- Use one method per set: HTML `link` elements, HTTP headers (useful for PDFs) or the XML sitemap.
- Each version lists itself and every other version. If two pages do not point to each other, Google ignores the annotations.
- Codes are an ISO 639-1 language, optionally followed by an ISO 3166-1 Alpha 2 region: `en`, `en-GB`, `pt-BR`. A region alone, such as `uk`, is not valid, and `uk` is the code for Ukrainian.
- Add `x-default` for the page shown when no other version matches, such as a language selector or global page.
- Use absolute URLs that return 200, are indexable and are canonical. Each localized page's canonical points to itself, not to another language.

See [hreflang examples](references/hreflang-examples.md).

## Localization

- Google detects language from visible content, not from `hreflang` or the `lang` attribute. Translate the whole page: title, meta description, headings, body, image `alt` text, structured data and navigation.
- Localize currency, units, dates, phone formats, legal text and examples, not only the language.
- Do not redirect visitors automatically by IP address or browser language. Suggest the likely version and let people switch.

## Workflow

1. Map every page to its equivalents across locales and find gaps.
2. Validate existing annotations: return links, codes, URLs, canonicals and status codes.
3. Generate annotations from one locale mapping in the CMS or build, not by hand per page.
4. Verify on the rendered pages or the sitemap.

## Output

Locale map, list of hreflang errors with affected URLs, corrected markup or sitemap, and localization gaps.

## References

- [Localized versions of your pages](https://developers.google.com/search/docs/specialty/international/localized-versions)
- [Managing multi-regional and multilingual sites](https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites)
