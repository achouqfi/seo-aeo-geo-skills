# GitHub repository settings

The repository is published at <https://github.com/achouqfi/seo-aeo-geo-skills>.

## Description

> 27 open-source agent skills for SEO, AEO and GEO: technical audits, Core Web Vitals, schema, content, local, ecommerce, international and AI search visibility. Works with Claude Code, Codex and any Agent Skills agent.

## Topics

GitHub allows up to 20 topics.

`agent-skills`, `claude-code`, `claude-code-plugin`, `codex`, `seo`, `search-engine-optimization`, `technical-seo`, `aeo`, `geo`, `answer-engine-optimization`, `generative-engine-optimization`, `ai-search`, `core-web-vitals`, `structured-data`, `schema-org`, `json-ld`, `local-seo`, `ecommerce-seo`, `content-strategy`, `search-console`

## Apply them

Run this from the local checkout with GitHub CLI signed in (`gh auth login`):

```sh
gh repo edit \
  --description '27 open-source agent skills for SEO, AEO and GEO: technical audits, Core Web Vitals, schema, content, local, ecommerce, international and AI search visibility. Works with Claude Code, Codex and any Agent Skills agent.' \
  --add-topic agent-skills --add-topic claude-code --add-topic claude-code-plugin --add-topic codex \
  --add-topic seo --add-topic search-engine-optimization --add-topic technical-seo \
  --add-topic aeo --add-topic geo --add-topic answer-engine-optimization \
  --add-topic generative-engine-optimization --add-topic ai-search --add-topic core-web-vitals \
  --add-topic structured-data --add-topic schema-org --add-topic json-ld \
  --add-topic local-seo --add-topic ecommerce-seo --add-topic content-strategy --add-topic search-console
```

## Recommended settings

- Enable issues and private vulnerability reporting.
- Protect `main` with a ruleset that requires the "Validate repository" check and a pull request.
- Enable Discussions if maintainers want a separate place for questions.

## Commit author email

Commits are public. Use the GitHub-provided noreply address for this repository if your configured email is private:

```sh
git config --local user.email YOUR_GITHUB_NOREPLY_EMAIL
```

See the GitHub documentation on [topics](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/classifying-your-repository-with-topics) and [rulesets](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets).
