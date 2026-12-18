---
name: programmatic-seo
description: Plan, build and quality-check pages generated at scale from data, such as locations, integrations, comparisons, templates or glossaries, so each page is useful and avoids scaled content and doorway abuse. Use for programmatic SEO and template-driven landing pages.
---

# Programmatic SEO

Pages built from a template are worth publishing only when each one gives the visitor something specific they need. Google's spam policies cover scaled content abuse, where many pages are made mainly to manipulate rankings, and doorway abuse, where pages target similar queries without unique value. This applies however the pages are produced, including with AI.

## Workflow

1. **Validate the pattern.** Show evidence that people search for the pattern (for example "[tool] integration with [app]" or "[service] in [city]") from supplied keyword data or Search Console. Estimate how many combinations have real demand.
2. **Check the data.** The dataset is the value. List the fields each page will show and where they come from: first-party data, licensed data, or user content. Note freshness and accuracy, and get permission for third-party data.
3. **Design the template.** Main answer first, then the page-specific data, useful comparisons, and links to related pages. Avoid filler text that changes only the keyword.
4. **Set quality gates.** Define the minimum data a page needs to be published, such as a required number of filled fields or real listings. Pages below the gate stay unpublished or `noindex`.
5. **Link and submit.** Build hub pages that link to the generated pages, add breadcrumbs, and list the pages in segmented sitemaps so indexing can be tracked per pattern.
6. **Roll out in stages.** Publish a sample, watch indexing and performance in Search Console, review real pages by hand, then expand.
7. **Maintain.** Refresh data on a schedule, and redirect or remove pages whose data disappears.

## Output

- Page pattern spec: target query pattern, demand evidence, number of pages, URL format
- Data spec: fields, sources, update frequency, quality gate
- Template outline and a reviewed sample page
- Launch and monitoring plan

## References

- [Spam policies](https://developers.google.com/search/docs/essentials/spam-policies)
- [Using generative AI content](https://developers.google.com/search/docs/fundamentals/using-gen-ai-content)
- [Creating helpful content](https://developers.google.com/search/docs/fundamentals/creating-helpful-content)
- [Build and submit a sitemap](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap)
