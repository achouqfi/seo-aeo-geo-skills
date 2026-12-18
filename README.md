# SEO AEO GEO Skills

Open-source agent skills for **SEO audits, answer engine optimization (AEO), generative engine optimization (GEO), and Schema.org JSON-LD**. Use the skills with Codex, Claude Code, or other agents that support the Agent Skills format.

[Contribute](CONTRIBUTING.md) · [Code of conduct](CODE_OF_CONDUCT.md) · [Security policy](SECURITY.md) · [MIT license](LICENSE)

## Skill catalog

| Skill | What it produces |
| --- | --- |
| [seo-aeo-geo-audit](skills/seo-aeo-geo-audit/SKILL.md) | Evidence-based technical, content, structured data and crawler audit with prioritized fixes |
| [content-aeo-geo-optimizer](skills/content-aeo-geo-optimizer/SKILL.md) | Answer-first article drafts and revisions with source checks |
| [schema-jsonld-generator](skills/schema-jsonld-generator/SKILL.md) | Organization, Article, FAQPage and Product JSON-LD with validation guidance |
| [topic-cluster-planner](skills/topic-cluster-planner/SKILL.md) | Pillar and supporting page maps with search intent and internal links |
| [audit](skills/audit/SKILL.md) | `/audit` review for technical SEO, AEO and GEO issues |
| [report](skills/report/SKILL.md) | `/report` stakeholder reports from audit findings and evidence |
| [improve](skills/improve/SKILL.md) | `/improve` implementation of requested SEO, AEO and GEO fixes |

## Quick start

### Codex

Clone this repository, then copy the desired skill folders into your project's discovery directory. Replace `/path/to/your-project` with your project path.

```sh
git clone https://github.com/achouqfi/seo-aeo-geo-skills.git
cd seo-aeo-geo-skills
mkdir -p /path/to/your-project/.agents/skills
cp -R skills/* /path/to/your-project/.agents/skills/
```

For personal use, copy the folders into `~/.agents/skills/`. Avoid duplicate skill names in discovery locations. Restart Codex if changes do not appear.

### Install project commands in Codex and Claude Code

To add the three project commands to both tools, run this from the cloned skills repository:

```sh
python3 scripts/install_project_skills.py /path/to/your-project
```

The installer adds the skills to `.agents/skills/` for Codex and `.claude/skills/` for Claude Code. It stops if any destination already exists; review those files first, or pass `--force` to update matching skill files.

For the current project, you can run the installer with `.` as the path:

```sh
python3 /path/to/seo-aeo-geo-skills/scripts/install_project_skills.py .
```

In Claude Code, invoke `/audit`, `/report`, or `/improve`. In Codex, invoke `$audit`, `$report`, or `$improve`, or open `/skills` and select a skill. Codex does not document arbitrary project skill names as standalone slash commands; typing `/audit` is not a portable Codex invocation. See the [Claude Code skills guide](https://code.claude.com/docs/en/skills) and [Codex skills guide](https://learn.chatgpt.com/docs/build-skills).

If you install the Claude Code plugin instead, its skills are namespaced by the plugin name, for example `/seo-aeo-geo-skills:audit`. The project installer above provides the short names.

### Claude Code

From a Claude Code session, add the marketplace from GitHub and install the plugin.

```text
/plugin marketplace add achouqfi/seo-aeo-geo-skills
/plugin install seo-aeo-geo-skills@seo-aeo-geo-skills
```

To use a local clone instead, run `/plugin marketplace add /absolute/path/to/seo-aeo-geo-skills`. For a temporary session, run `claude --plugin-dir /absolute/path/to/seo-aeo-geo-skills`.

## Example prompts

- Audit https://example.com for indexing blockers. Include evidence, coverage and prioritized fixes.
- Rewrite this article to answer the main question early and preserve its citations.
- Generate Article and Organization JSON-LD using the verified details I provide.
- Plan a homemade bread topic cluster using these existing URLs. Include intent and internal links.

The skills provide guidance and drafts. Live changes require authorization. Search rankings, rich results and AI citations are not guaranteed.

## Repository layout

```text
skills/                Agent skill instructions and supporting resources
.claude-plugin/        Claude Code plugin and marketplace manifests
.github/               GitHub Actions and contribution templates
tests/                 Offline repository checks
```

## Development

Python 3.9 or newer is required for the offline checks. Claude Code is optional for plugin validation.

```sh
python3 -m unittest discover -s tests -v
claude plugin validate .
```

See [CONTRIBUTING.md](CONTRIBUTING.md) for adding skills, reporting issues and submitting pull requests. GitHub Actions runs the offline checks on pushes and pull requests.

Repository maintainers can use the [GitHub settings guide](docs/github-settings.md) for the suggested description and search topics.

## Documentation

- [Agent Skills specification](https://agentskills.io/specification)
- [Codex skills](https://learn.chatgpt.com/docs/build-skills)
- [Claude marketplaces](https://code.claude.com/docs/en/plugins/create-marketplace)
- [Google AI search guidance](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide)
- [Schema.org](https://schema.org/)
- [OpenAI crawler guidance](https://developers.openai.com/api/docs/bots)

## License

Released under the [MIT license](LICENSE).
