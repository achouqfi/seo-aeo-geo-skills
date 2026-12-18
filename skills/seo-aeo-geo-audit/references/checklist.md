# Audit checklist

## Evidence and scoring

For each applicable check record the URL or scope, evidence, date and result. Score 2 when the stated condition is met, 1 when partially met across the sampled scope, and 0 when it fails. Use unknown when evidence is missing and N/A when the check does not apply. Explain partial scores.

Score = earned points / (2 × assessed checks). Coverage = assessed checks / applicable checks. Exclude N/A from both denominators and unknown checks from the score denominator. Report no score if no checks were assessed. Scores are internal heuristics. Report sample size and critical blockers independently.

## Checks

| Area | Condition to assess |
| --- | --- |
| HTTP | Intended indexable URLs return successful responses without unintended redirect chains. |
| Canonical | Declared canonicals point to intended accessible canonical URLs and signals are consistent. |
| Indexing | Intended pages have no unintended noindex directives in HTML or HTTP headers. |
| Discovery | Important URLs have crawlable internal links and are included in appropriate sitemaps. |
| Rendering | Main content and links are accessible in rendered mobile pages. |
| Experience | Available field performance data meets the relevant current targets. Label lab data separately. |
| Intent | Page content satisfies the identified audience need and query intent. |
| Answers | Important questions receive clear, accurate answers in context. |
| Original value | Content provides useful original examples, evidence or analysis. |
| Trust | Claims are attributable and author or source details are accurate where relevant. |
| Structure | Titles and headings describe the content and support navigation. |
| Schema syntax | Present JSON-LD parses successfully. Use N/A when markup is unnecessary and absent. |
| Schema accuracy | Markup uses appropriate types and agrees with visible content. |
| Feature eligibility | Where a search feature is targeted, current requirements are met. |
| Crawler access | Intended crawlers can access relevant paths under the owner's policy. |

## Crawler review

Check current official operator documentation for user agents and behavior. Examples include Googlebot, Bingbot, OAI-SearchBot, GPTBot, ChatGPT-User, Claude-SearchBot, ClaudeBot, PerplexityBot and Applebot. Record each bot's purpose and evaluate matching robots.txt groups and paths. Check CDN/WAF responses and logs when available.

Robots directives control crawling according to each operator's behavior. A blocked URL can still be indexed from links. A noindex directive must be accessible to the crawler to be observed. Access does not guarantee indexing or citation. Do not change training access without owner authorization.

## References

- [Google robots guidance](https://developers.google.com/search/docs/crawling-indexing/robots/intro)
- [Google noindex guidance](https://developers.google.com/search/docs/crawling-indexing/block-indexing)
- [OpenAI crawler guidance](https://developers.openai.com/api/docs/bots)
