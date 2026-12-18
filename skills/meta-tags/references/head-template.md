# Head template

Example values are illustrative. Replace them with the page's real data.

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Sourdough starter guide: feed, store and fix it | Example Bakery</title>
  <meta name="description" content="How to make a sourdough starter, how often to feed it, and what to do when it smells sour or stops rising.">
  <link rel="canonical" href="https://example.com/guides/sourdough-starter">

  <!-- Only on translated or regional versions -->
  <link rel="alternate" hreflang="en" href="https://example.com/guides/sourdough-starter">
  <link rel="alternate" hreflang="fr" href="https://example.com/fr/guides/levain">
  <link rel="alternate" hreflang="x-default" href="https://example.com/guides/sourdough-starter">

  <meta property="og:type" content="article">
  <meta property="og:title" content="Sourdough starter guide">
  <meta property="og:description" content="Make, feed, store and fix a sourdough starter.">
  <meta property="og:url" content="https://example.com/guides/sourdough-starter">
  <meta property="og:image" content="https://example.com/images/sourdough-starter-1200x630.jpg">
  <meta property="og:site_name" content="Example Bakery">
  <meta name="twitter:card" content="summary_large_image">
</head>
```

## Pages that should not be indexed

```html
<meta name="robots" content="noindex">
```

For PDFs and other non-HTML files, send the `X-Robots-Tag: noindex` HTTP header instead. The page must stay crawlable for Google to see either rule.

## Framework notes

Confirm each API in the documentation for the version the project uses.

- **Next.js App Router:** export `metadata` or `generateMetadata` from `layout` and `page` files; set `metadataBase` once so relative URLs become absolute.
- **Nuxt:** `useSeoMeta` and `useHead` in pages or layouts.
- **Astro:** a shared layout component that receives title, description and canonical as props.
- **WordPress:** the theme's `wp_head` output or the installed SEO plugin's settings; avoid two plugins printing the same tags.
- **Static HTML:** a shared partial or build-time template, so every page gets the same structure.
