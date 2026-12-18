# Contributing

See the [GitHub workflow](docs/github-workflow.md) for branch, review and security practices.

Contributions to skills, references, examples and tests are welcome. You can start with a small documentation correction or propose a new skill through an issue.

## Report an issue

Use the issue templates for bugs and feature requests. Include the skill name, a minimal example, expected behavior and actual behavior. Remove secrets and private client data. Report vulnerabilities privately as described in [SECURITY.md](SECURITY.md).

## Local setup

1. Fork and clone the repository, then create a branch for your change.
2. Edit the relevant skill under `skills/`. Keep its folder name and frontmatter name identical. For a new skill, add it to the README catalog, update the skill count and bump the version in `.claude-plugin/plugin.json`.
3. Run `python3 -m unittest discover -s tests -v` from the root. If Claude Code is installed, also run `claude plugin validate .`.
4. Try your change in a real agent: `python3 install.py /path/to/test-project --force` installs your working copy. Test the skill with a realistic prompt when changing its behavior, and include the prompt and a summary of the result in your pull request.
5. Open a pull request describing the change and linking any relevant issue.

## Skill guidelines

- Give each skill a concise, specific description that explains when it applies.
- Keep the main instructions focused. Put detailed reference material in the skill's own `references/` or `assets/` directory and link it from `SKILL.md`.
- Link to official documentation for changing search engine or platform requirements. Label heuristics and uncertainty.
- Avoid fabricated facts, citations, ranking promises or unapproved publishing actions.
- Include tests for new structured assets or packaging behavior. Keep offline tests free of external services and credentials.

## Review

Maintainers review changes for accuracy, usefulness and compatibility. Keep pull requests focused and respond to review feedback. All contributions are subject to the [Code of Conduct](CODE_OF_CONDUCT.md) and the [MIT license](LICENSE).
