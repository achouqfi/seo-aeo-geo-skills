---
name: ecommerce-seo
description: Improve SEO for online stores, covering product and category pages, Product and merchant listing structured data, faceted navigation, variants, pagination, and out-of-stock or discontinued items. Use for ecommerce, catalog and marketplace SEO.
---

# Ecommerce SEO

## Page types

- **Category pages.** Usually the main targets for broad commercial queries. Give them a clear heading, a short helpful introduction, crawlable links to products, and useful filters.
- **Product pages.** Unique descriptions, specifications, real photos, price and availability, shipping and returns information, and genuine reviews. Rewrite manufacturer descriptions where possible: copied text adds nothing.
- **Guides and comparisons.** Support buying decisions and link to the categories and products they mention.

## Crawling and duplicates

- **Faceted navigation.** Decide which filter combinations deserve their own indexable pages, based on real demand. Keep the rest out of crawling, for example with robots.txt rules on filter parameters. Canonical tags and `nofollow` are less effective for this. Return 404 when a filter combination has no results.
- **Pagination.** Give each page its own URL and link pages with `<a href>`. Google no longer uses `rel="next"` and `rel="prev"`.
- **Variants.** Choose one approach: one product URL with variant options, or separate variant URLs with distinct content and a consistent canonical strategy.
- **Sorting and tracking parameters.** Keep them out of internal links and sitemaps.

## Stock changes

- Temporarily out of stock: keep the page live, show the expected date if known, and set availability in structured data.
- Permanently discontinued: redirect to the closest replacement or category when one truly fits; otherwise return 404 or 410. Keep pages that still attract links or useful traffic, with alternatives.

## Structured data

- **Product snippets** suit pages where people cannot buy directly, such as reviews. They need `name` plus `review`, `aggregateRating` or `offers`.
- **Merchant listings** suit pages where people can buy. They need `name`, `image` and `offers`, with a price above zero and `priceCurrency`.
- Check Google's current requirements before implementing, keep markup identical to visible prices and stock, and never add ratings or reviews that don't exist. Use the `schema-jsonld-generator` skill.

## Output

Findings by template (category, product, filters, search, cart), with example URLs, fixes and priority. Include a facet plan table: facet, demand evidence, indexable yes or no, method.

## References

- [Product structured data overview](https://developers.google.com/search/docs/appearance/structured-data/product)
- [Merchant listing structured data](https://developers.google.com/search/docs/appearance/structured-data/merchant-listing)
- [Product snippet structured data](https://developers.google.com/search/docs/appearance/structured-data/product-snippet)
- [Faceted navigation](https://developers.google.com/search/docs/crawling-indexing/crawling-managing-faceted-navigation)
- [Pagination](https://developers.google.com/search/docs/specialty/ecommerce/pagination-and-incremental-page-loading)
