---
name: schema-jsonld-generator
description: Generate and review JSON-LD for Organization, Article, FAQPage and Product using verified page details. Use when adding or reviewing structured data.
---

# JSON-LD generation

Read [assets/templates.json](assets/templates.json) for illustrative starter objects. Replace every example value with verified facts.

1. Identify the page purpose, canonical URL and visible facts. Choose only types that describe the page. Omit unknown optional properties and request missing essential facts.
2. Use stable absolute @id URLs to connect related entities where useful. Choose Person or Organization for authors as appropriate. Never fabricate reviews, ratings, prices, availability or dates.
3. For Product, distinguish a product snippet from a merchant listing. Check current Google requirements for the intended feature and include genuine offers or reviews only when available and applicable.
4. For FAQPage, mark up visible questions and answers. Google retired FAQ rich results in May 2026. Use FAQPage for semantic description when appropriate, without promising Google rich results.
5. Serialize valid JSON. For HTML, place it in a script element with type application/ld+json. Escape less-than characters in serialized JSON as \u003c when embedding untrusted text.
6. Parse the output, check property types against Schema.org and compare with visible content. Report local syntax checks separately from external validation and search eligibility.

Return the markup, missing information and validation results. Do not deploy without authorization.

References include [Schema.org](https://schema.org/), [Google structured data guidance](https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data) and [Google documentation updates](https://developers.google.com/search/updates).
