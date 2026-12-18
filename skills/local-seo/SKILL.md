---
name: local-seo
description: Improve visibility in local search and maps for businesses with storefronts or service areas, covering Google Business Profile, name-address-phone consistency, location pages, reviews and LocalBusiness markup. Use for local SEO audits and single- or multi-location businesses.
---

# Local SEO

Google says local results are based mainly on relevance, distance and prominence, which it also calls popularity: how well known a business is. More reviews and positive ratings can help. There is no way to pay for a better local ranking on Google.

## Workflow

1. **Business facts.** Collect the real-world business name, address or service area, phone, hours, categories, services and website for each location from the owner. These facts are the source of truth for every channel.
2. **Google Business Profile.** With data or access the owner provides, check that:
   - the name matches the real-world name used on the storefront, website and stationery, with nothing added such as keywords or locations;
   - the address contains only the physical location; service-area businesses hide their address;
   - categories, hours (including holiday hours), services, photos and the website link are accurate and current.
3. **Consistency.** Compare name, address and phone across the website, profiles, major directories and industry or local listings. List mismatches with where they appear.
4. **Website.**
   - One page per real location with unique, useful content: address, map, hours, directions, parking, local services, staff, photos and reviews from that location. Avoid near-identical city pages, which can be doorway abuse.
   - A crawlable store locator that links to each location page.
   - `LocalBusiness` structured data (or a more specific subtype) with at least `name` and `address`, matching the visible page. Use the `schema-jsonld-generator` skill.
5. **Reviews.** Ask all customers for reviews in a simple way. Never offer incentives for reviews or ask only happy customers. Respond to reviews professionally. Review markup that a business writes about itself is not eligible for star results.
6. **Local content and links.** Local partnerships, sponsorships, events and press earn relevant mentions; see `backlink-review`.

## Output

- Location fact sheet and inconsistency list
- Profile and website findings with fixes, by location
- Review process recommendations that follow platform policies

Profile changes require the owner's access and approval.

## References

- [How Google ranks local results](https://support.google.com/business/answer/7091)
- [Business Profile guidelines](https://support.google.com/business/answer/3038177)
- [Maps user contributed content policy](https://support.google.com/contributionpolicy/answer/7400114)
- [LocalBusiness structured data](https://developers.google.com/search/docs/appearance/structured-data/local-business)
- [Review snippet rules](https://developers.google.com/search/docs/appearance/structured-data/review-snippet)
- [Spam policies: doorway abuse](https://developers.google.com/search/docs/essentials/spam-policies)
