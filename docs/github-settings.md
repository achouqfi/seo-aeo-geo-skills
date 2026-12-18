# GitHub repository settings

Suggested repository name

`seo-aeo-geo-skills`

Suggested description

> Open-source Codex and Claude Code agent skills for SEO audits, AEO, GEO, Schema.org JSON-LD and topic cluster planning.

Suggested topics

`agent-skills`, `codex`, `claude-code`, `seo`, `aeo`, `geo`, `search-engine-optimization`, `answer-engine-optimization`, `generative-engine-optimization`, `structured-data`, `json-ld`, `schema-org`, `content-strategy`, `ai-search`

## First publication

Review the files and Git author email before committing. If the configured email is private, set the repository-local email to the GitHub-provided noreply address from your account settings.

```sh
git config --local user.email YOUR_GITHUB_NOREPLY_EMAIL
git add .
git diff --cached --stat
git commit -m "Initial release of SEO AEO GEO agent skills"
```

When ready to publish publicly, use GitHub CLI from the repository root.

```sh
gh repo create seo-aeo-geo-skills --public --source . --remote origin --push \
  --description "Open-source Codex and Claude Code agent skills for SEO audits, AEO, GEO and JSON-LD."
```

## Apply topics

After creating and pushing the GitHub repository, run the following from its local checkout with GitHub CLI authenticated.

```sh
gh repo edit --description 'Open-source Codex and Claude Code agent skills for SEO audits, AEO, GEO, Schema.org JSON-LD and topic cluster planning.' \
  --add-topic agent-skills --add-topic codex --add-topic claude-code \
  --add-topic seo --add-topic aeo --add-topic geo \
  --add-topic search-engine-optimization --add-topic answer-engine-optimization \
  --add-topic generative-engine-optimization --add-topic structured-data \
  --add-topic json-ld --add-topic schema-org --add-topic content-strategy --add-topic ai-search
```

In repository settings, enable issues and private vulnerability reporting. Consider requiring the validation check on pull requests through a branch ruleset. Enable Discussions if the maintainers want a separate place for questions.

See [GitHub topics documentation](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/classifying-your-repository-with-topics).
