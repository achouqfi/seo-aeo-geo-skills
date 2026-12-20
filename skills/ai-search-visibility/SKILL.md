---
name: ai-search-visibility
description: Assess and improve how a site is found, understood and cited by AI search experiences such as Google AI Overviews and AI Mode, ChatGPT search, Perplexity and Claude. Use for GEO and AEO reviews, AI crawler access, llms.txt questions and tracking AI referrals.
---

# AI search visibility

AI search features mostly draw on the same foundations as classic search: pages that crawlers can reach, that are indexed, and that answer questions clearly with trustworthy facts. There is no shortcut markup that guarantees citations.

## Workflow

1. **Check eligibility per platform.** Use the [AI crawler reference](references/ai-crawlers.md).
   - **Google AI Overviews and AI Mode:** a page must be indexed and eligible to show with a snippet, and the site must be included in Search generative AI features in Search Console. No special markup, AI text files or Markdown copies are needed.
   - **ChatGPT search:** sites that block `OAI-SearchBot` are not shown in ChatGPT search answers.
   - **Perplexity, Claude and Apple:** allow the search crawlers `PerplexityBot`, `Claude-SearchBot` and `Applebot`. Claude and Apple have separate controls for training (`ClaudeBot`, `Applebot-Extended`).
2. **Audit access.** Read robots.txt per user agent, check CDN or firewall bot rules, and look for the bots in server logs. Verify suspicious traffic against the operator's published IP ranges where offered.
3. **Review content readiness.**
   - Answer likely questions directly, near the top of the relevant section, with specifics.
   - Publish original facts: data, prices, specs, steps, policies, first-hand experience.
   - Keep facts about the organization, products and people consistent across the site and its official profiles, and connect them with structured data and `sameAs` links.
   - Show authors, dates and sources so claims can be checked.
   - Make important text available as HTML text, not only inside images, video or scripts.
4. **Decide snippet and training controls with the owner.** In Google, `nosnippet`, `data-nosnippet` and `max-snippet` limit how content is used in AI Overviews and AI Mode, and `noindex` removes the page entirely. `Google-Extended` controls use for Gemini training and grounding outside Search; it does not affect Google Search. Present the trade-offs; do not decide for the owner.
5. **Treat llms.txt as optional.** It is a community proposal, not a standard. Google Search ignores it. Add one only if the owner wants it, and do not promise any visibility effect.
6. **Measure.** Track referrals in analytics from domains such as `chatgpt.com`, `perplexity.ai`, `gemini.google.com`, `copilot.microsoft.com` and `claude.ai`. Google reports AI Overviews and AI Mode traffic in Search Console. For manual checks, record the prompt, platform, date, location and cited URLs, and treat small samples as anecdotes: answers change between runs.

## Output

- Access matrix: crawler, purpose, allowed or blocked, evidence
- Content findings with page URLs and specific fixes
- Owner decisions needed, with the trade-off of each
- Measurement plan using available analytics

Never claim a site will be cited, and do not change crawler access without the owner's approval.

## References

- [Google: optimizing for generative AI features](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide)
- [Google: generative AI controls](https://developers.google.com/search/docs/fundamentals/gen-ai-controls)
- [Google-Extended](https://developers.google.com/crawling/docs/google-extended)
- [OpenAI crawlers](https://developers.openai.com/api/docs/bots)
- [Perplexity crawlers](https://docs.perplexity.ai/guides/bots)
- [Anthropic crawlers](https://support.claude.com/en/articles/8896518)
- [Applebot](https://support.apple.com/en-us/119829)
- [llms.txt proposal](https://llmstxt.org/)
