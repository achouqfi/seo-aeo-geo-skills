---
name: on-page-seo
description: Review and improve one page's title, meta description, headings, body content, internal links, images and structured data against its target query and search intent. Use for single-page SEO reviews, landing page optimization and title or description rewrites.
---

# On-page SEO review

Inputs: a URL or source file, the target query or topic, and the audience. If no target query is given, infer the main topic from the page and say that you did.

## Workflow

1. **Capture the page.** Record status code, canonical, robots directives, `<title>`, meta description, H1–H3 outline, approximate length of the main content, internal and external links, images and their `alt` text, and any JSON-LD.
2. **Check intent.** Decide whether the page type (guide, product, category, tool, comparison, local page) matches what people searching the query want. Look at current results when you can and note what kinds of pages rank.
3. **Title.** Unique, descriptive, main topic first, consistent with the H1. Google sets no length limit but shortens long titles to fit the screen and may rewrite titles that are vague, stuffed with keywords or unlike the page.
4. **Meta description.** Unique, accurate and useful for deciding to click. There is no length limit; snippets are cut to fit the device. Google often builds the snippet from page text, so the opening paragraph matters as much.
5. **Headings and content.** One clear main heading. Sections follow the reader's questions. The main question is answered early. The page adds original detail such as examples, data, steps or first-hand experience. No keyword stuffing.
6. **Links.** Descriptive anchor text to and from related pages; no broken or redirected internal links. Mark paid links `rel="sponsored"` and user-generated links `rel="ugc"`.
7. **Images.** Content images are real `<img>` elements with meaningful `alt` text and set dimensions. See the `image-seo` skill for depth.
8. **Structured data.** Markup matches visible content. Use the `schema-jsonld-generator` skill for changes.
9. **Trust.** Clear author or organization, an update date when freshness matters, and sources next to factual claims.

## Output

- Table: element, current value, issue, recommended change, priority
- Two title options, two meta description options and an H1, when they need work
- Content gaps: questions the page should answer, with the evidence that suggests them

Edit source files only when the user asks. Do not promise ranking changes.

## References

- [Title links](https://developers.google.com/search/docs/appearance/title-link)
- [Snippets and meta descriptions](https://developers.google.com/search/docs/appearance/snippet)
- [SEO starter guide](https://developers.google.com/search/docs/fundamentals/seo-starter-guide)
- [Creating helpful content](https://developers.google.com/search/docs/fundamentals/creating-helpful-content)
- [Qualify outbound links](https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links)
