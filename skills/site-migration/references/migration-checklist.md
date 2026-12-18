# Migration checklist

Mark each item done, not applicable, or blocked, with evidence.

## Before launch

- [ ] Baseline saved: old URL list with status, title, canonical; Search Console and analytics exports for the last 3–12 months
- [ ] Pages with backlinks and top landing pages identified
- [ ] Redirect map complete, one-to-one, reviewed by the content owner
- [ ] No redirect chains or loops in the map
- [ ] Templates keep titles, descriptions, headings, structured data, hreflang and canonicals
- [ ] Internal links, navigation and sitemaps use new final URLs
- [ ] Staging protected by authentication
- [ ] Analytics and Search Console set up for the new host
- [ ] Rollback plan agreed

## Launch day

- [ ] Redirects live and returning 301 or 308
- [ ] Staging `noindex` and `Disallow: /` removed from production
- [ ] robots.txt and new sitemaps published and submitted
- [ ] Change of Address submitted (domain or subdomain moves only)
- [ ] Spot check of top pages: one hop, 200 at destination, correct canonical

## After launch

- [ ] Full crawl of the old URL list: every URL redirects once to a 200 page
- [ ] 404s from logs and Search Console reviewed and fixed where a match exists
- [ ] Indexing and performance compared with the baseline weekly
- [ ] Important external links updated where the owner can request it
- [ ] Redirects kept for at least one year, and longer for pages that still get traffic
