# hreflang examples

URLs are illustrative.

## HTML, in the head of every version

The same block appears on all three pages, including a link to the page itself.

```html
<link rel="alternate" hreflang="en-US" href="https://example.com/us/pricing">
<link rel="alternate" hreflang="en-GB" href="https://example.com/uk/pricing">
<link rel="alternate" hreflang="de" href="https://example.com/de/preise">
<link rel="alternate" hreflang="x-default" href="https://example.com/pricing">
```

## XML sitemap

Each URL entry lists every version, including itself. Declare the `xhtml` namespace.

```xml
<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"
        xmlns:xhtml="http://www.w3.org/1999/xhtml">
  <url>
    <loc>https://example.com/us/pricing</loc>
    <xhtml:link rel="alternate" hreflang="en-US" href="https://example.com/us/pricing"/>
    <xhtml:link rel="alternate" hreflang="de" href="https://example.com/de/preise"/>
    <xhtml:link rel="alternate" hreflang="x-default" href="https://example.com/pricing"/>
  </url>
  <url>
    <loc>https://example.com/de/preise</loc>
    <xhtml:link rel="alternate" hreflang="en-US" href="https://example.com/us/pricing"/>
    <xhtml:link rel="alternate" hreflang="de" href="https://example.com/de/preise"/>
    <xhtml:link rel="alternate" hreflang="x-default" href="https://example.com/pricing"/>
  </url>
</urlset>
```

## HTTP header, for files such as PDFs

```text
Link: <https://example.com/us/guide.pdf>; rel="alternate"; hreflang="en-US",
      <https://example.com/de/leitfaden.pdf>; rel="alternate"; hreflang="de"
```

## Common errors

| Error | Fix |
| --- | --- |
| Missing return link | Add the reciprocal annotation on the other page |
| Missing self-reference | Include the page's own URL in its set |
| `en-UK` or `uk` for Britain | Use `en-GB` |
| Region without language, such as `us` | Use `en-US` |
| hreflang URL redirects or is `noindex` | Point to the final, indexable URL |
| Canonical points to another language | Make each version canonicalize to itself |
