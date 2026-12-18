---
name: image-seo
description: Audit and optimize images for search and speed, covering alt text, file names, formats, responsive markup, lazy loading, dimensions, image sitemaps and structured data images. Use for image SEO, Google Images visibility and image performance work.
---

# Image SEO

## Rules

- **Markup.** Put content images in `<img>` or `<picture>` elements. Google does not index images set as CSS backgrounds.
- **Formats.** Google Images supports BMP, GIF, JPEG, PNG, WebP, SVG and AVIF. Prefer AVIF or WebP for photos, with a fallback when the audience needs one; SVG for logos and icons.
- **Alt text.** Describe what the image shows in context, in a short phrase. Decorative images get `alt=""`. Do not stuff keywords.
- **File names and context.** Use descriptive file names (`red-trail-running-shoe.jpg`, not `IMG_0412.jpg`) and place images near the text they illustrate, with captions where useful.
- **Responsive images.** Use `srcset` and `sizes` or `<picture>`, and always keep a fallback `src`.
- **Dimensions.** Set `width` and `height` (or CSS `aspect-ratio`) so the layout does not shift while images load.
- **Loading.** Lazy-load images below the fold with `loading="lazy"`. Never lazy-load the main above-the-fold image; give it `fetchpriority="high"` instead.
- **Compression.** Serve images at the size they are displayed, compressed, from a cache-friendly URL or CDN.
- **Discovery.** Images loaded only by script or hidden behind interaction may be missed; list important ones in an image sitemap, which may point at a CDN host.
- **Previews.** `max-image-preview:large` in the robots `meta` tag allows large image previews in results.
- **Structured data images.** Follow each feature's image rules; for example, Google recommends several aspect ratios for Article images and a logo of at least 112×112 px for Organization.

## Workflow

1. Inventory images on representative templates: URL, file size, format, rendered size, intrinsic size, `alt`, `loading`, dimensions.
2. Flag missing or unhelpful alt text, oversized files, missing dimensions, lazy-loaded hero images and CSS-only content images.
3. Propose fixes at the component or template level, such as a shared image component, and write alt text from the visible context.
4. Verify in the rendered HTML and with a lab performance test.

## Output

Table of image, page, issue, fix and expected effect, then the code changes. Do not invent alt text for images you cannot see or describe from context; ask instead.

## References

- [Google image SEO best practices](https://developers.google.com/search/docs/appearance/google-images)
- [Optimize LCP](https://web.dev/articles/optimize-lcp)
- [Robots meta tag](https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag)
