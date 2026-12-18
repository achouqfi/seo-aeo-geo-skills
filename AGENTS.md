# Repository guidance

Follow the [GitHub workflow](docs/github-workflow.md) for branches, reviews and repository hygiene.

This repository distributes reusable Agent Skills for SEO, AEO and GEO.

- Keep each skill under `skills/<name>/SKILL.md` with matching name and a specific description.
- Keep resources portable within each skill directory.
- Verify changing platform requirements against official documentation and link the source.
- Treat example data as illustrative. Never invent citations, metrics or business details.
- Run `python3 -m unittest discover -s tests -v` after changes. Run `claude plugin validate .` when Claude Code is available.
- Avoid unrelated edits and do not publish or deploy changes without authorization.
