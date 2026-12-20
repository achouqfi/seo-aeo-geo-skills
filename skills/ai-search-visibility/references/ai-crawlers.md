# AI and search crawlers

Checked against each operator's documentation on 2026-12-18. Names and behavior change: confirm on the linked page before relying on a row.

| Operator | Token | Purpose | robots.txt notes | Source |
| --- | --- | --- | --- | --- |
| Google | `Googlebot` | Google Search, including AI Overviews and AI Mode | Followed | [Google crawlers](https://developers.google.com/search/docs/crawling-indexing/googlebot) |
| Google | `Google-Extended` | Control token for Gemini training and grounding outside Search; not a separate crawler | Does not affect Google Search inclusion or ranking | [Google-Extended](https://developers.google.com/crawling/docs/google-extended) |
| OpenAI | `OAI-SearchBot` | ChatGPT search | Sites that block it are not shown in ChatGPT search answers; changes take about 24 hours | [OpenAI crawlers](https://developers.openai.com/api/docs/bots) |
| OpenAI | `GPTBot` | Training of generative AI foundation models | Blocking signals content should not be used for training | [OpenAI crawlers](https://developers.openai.com/api/docs/bots) |
| OpenAI | `ChatGPT-User` | Pages visited because a user asked | robots.txt rules may not apply | [OpenAI crawlers](https://developers.openai.com/api/docs/bots) |
| Anthropic | `Claude-SearchBot` | Search result quality for Claude users | Followed; supports `Crawl-delay` | [Anthropic crawlers](https://support.claude.com/en/articles/8896518) |
| Anthropic | `ClaudeBot` | Collecting content that may be used for training | Followed; supports `Crawl-delay` | [Anthropic crawlers](https://support.claude.com/en/articles/8896518) |
| Anthropic | `Claude-User` | Pages visited because a user asked | Followed | [Anthropic crawlers](https://support.claude.com/en/articles/8896518) |
| Perplexity | `PerplexityBot` | Surfacing and linking sites in Perplexity results; not for training foundation models | Manage access in robots.txt; changes can take up to 24 hours | [Perplexity crawlers](https://docs.perplexity.ai/guides/bots) |
| Perplexity | `Perplexity-User` | Pages fetched because a user asked | Generally ignores robots.txt | [Perplexity crawlers](https://docs.perplexity.ai/guides/bots) |
| Apple | `Applebot` | Search in Spotlight, Siri and Safari | Followed | [Applebot](https://support.apple.com/en-us/119829) |
| Apple | `Applebot-Extended` | Control token for training Apple's foundation models; does not crawl | Blocking it does not remove pages from Apple search | [Applebot](https://support.apple.com/en-us/119829) |
| Common Crawl | `CCBot` | Common Crawl's open web archive | Opt out with `User-agent: CCBot` and `Disallow: /` | [CCBot](https://commoncrawl.org/ccbot) |

OpenAI publishes IP ranges for its crawlers on the same documentation page; use them to verify traffic that claims to be one of its bots.
