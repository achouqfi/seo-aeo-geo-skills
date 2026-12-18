---
name: schema-jsonld-generator
description: Generate and review Schema.org JSON-LD for Organization, WebSite, Article, BreadcrumbList, Product, LocalBusiness and FAQPage using verified page details. Use when adding, fixing or validating structured data.
---

# JSON-LD generation

Read [assets/templates.json](assets/templates.json) for illustrative starter objects. Replace every example value with verified facts.

1. Identify the page purpose, canonical URL and visible facts. Choose only types that describe the page. Omit unknown optional properties and request missing essential facts.
2. Use stable absolute @id URLs to connect related entities where useful, for example the Organization as publisher of an Article. Choose Person or Organization for authors as appropriate. Never fabricate reviews, ratings, prices, availability or dates.
3. Check the current Google documentation for the feature you are targeting:
   - **Organization** and **Article** have no required properties; add the recommended ones that apply. Organization logos must be at least 112×112 px.
   - **Product:** distinguish a product snippet (`name` plus `review`, `aggregateRating` or `offers`) from a merchant listing (`name`, `image` and `offers` with a price above zero and `priceCurrency`).
   - **LocalBusiness** needs `name` and `address`. Reviews a business writes about itself are not eligible for star results.
   - **BreadcrumbList:** Google shows breadcrumbs on desktop results.
4. Know what Google has retired. FAQ rich results stopped showing in May 2026, and the sitelinks search box is gone, so `WebSite` markup does not need `SearchAction` for Google. FAQPage can still describe a visible FAQ semantically, but do not promise a Google rich result.
5. Serialize valid JSON. For HTML, place it in a script element with type application/ld+json. Escape less-than characters in serialized JSON as \u003c when embedding untrusted text.
6. Parse the output, check property types against Schema.org and compare with visible content. Report local syntax checks separately from external validation and search eligibility.

Return the markup, missing information and validation results. Do not deploy without authorization.

References include [Schema.org](https://schema.org/), [Google structured data guidance](https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data), the [Google structured data gallery](https://developers.google.com/search/docs/appearance/structured-data/search-gallery) and [Google documentation updates](https://developers.google.com/search/updates).
