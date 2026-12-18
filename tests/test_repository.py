"""Offline checks for skill packaging, the installer, bundled scripts and JSON-LD templates."""
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
INSTALLER = ROOT / "install.py"
SKILL_NAMES = sorted(p.name for p in SKILLS.iterdir() if p.is_dir())
COMMANDS = ("audit", "report", "improve")


def run(*args, env=None, check=True):
    return subprocess.run(
        [sys.executable, *map(str, args)],
        check=check, capture_output=True, text=True, env=env,
    )


class SkillPackagingTests(unittest.TestCase):
    def test_skill_frontmatter_and_resources(self):
        self.assertTrue(SKILL_NAMES)
        for name in SKILL_NAMES:
            folder = SKILLS / name
            with self.subTest(skill=name):
                text = (folder / "SKILL.md").read_text(encoding="utf-8")
                match = re.match(
                    r"---\nname: ([a-z0-9-]+)\ndescription: ([^\n]+)\n---\n",
                    text,
                )
                self.assertIsNotNone(match, "Missing expected frontmatter")
                found, description = match.groups()
                self.assertEqual(found, name)
                self.assertLessEqual(len(name), 64)
                self.assertRegex(name, r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
                self.assertTrue(description.strip())
                self.assertLessEqual(len(description), 1024)
                self.assertIn("Use ", description, "Say when to use the skill")
                self.assertLess(len(text.splitlines()), 500, "Keep SKILL.md under 500 lines")
                for target in re.findall(r"\]\(([^)]+)\)", text):
                    if urlparse(target).scheme or target.startswith("#"):
                        continue
                    resource = (folder / target.split("#")[0]).resolve()
                    self.assertTrue(resource.is_relative_to(folder.resolve()))
                    self.assertTrue(resource.is_file(), f"Missing resource: {target}")

    def test_command_skills_exist(self):
        for name in COMMANDS:
            with self.subTest(skill=name):
                self.assertIn(name, SKILL_NAMES)

    def test_readme_lists_every_skill(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        listed = set(re.findall(r"\(skills/([a-z0-9-]+)/SKILL\.md\)", readme))
        self.assertEqual(listed, set(SKILL_NAMES))
        count = re.search(r"\b(\d+) (?:open-source )?(?:agent )?skills\b", readme)
        self.assertIsNotNone(count, "README should state the number of skills")
        self.assertEqual(int(count.group(1)), len(SKILL_NAMES))

    def test_plugin_manifests(self):
        market = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
        plugin = json.loads((ROOT / ".claude-plugin/plugin.json").read_text())
        entries = market["plugins"]
        self.assertEqual(len(entries), 1)
        self.assertEqual(entries[0]["name"], plugin["name"])
        self.assertEqual((ROOT / entries[0]["source"]).resolve(), ROOT)
        self.assertRegex(plugin["version"], r"^\d+\.\d+\.\d+$")


class InstallerTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.project = Path(self.tmp.name) / "project"
        self.project.mkdir()

    def tearDown(self):
        self.tmp.cleanup()

    def installed(self, base, agent_dir):
        folder = base / agent_dir
        return sorted(p.name for p in folder.iterdir()) if folder.exists() else []

    def test_installs_every_skill_for_both_agents(self):
        result = run(INSTALLER, self.project)
        self.assertIn(f"Installed {len(SKILL_NAMES)} skill(s)", result.stdout)
        for agent_dir in (".claude/skills", ".agents/skills"):
            self.assertEqual(self.installed(self.project, agent_dir), SKILL_NAMES)
        copied = self.project / ".claude/skills/search-console-analysis/scripts/gsc_opportunities.py"
        self.assertTrue(copied.is_file())

    def test_selects_agent_and_skills(self):
        run(INSTALLER, self.project, "--agent", "codex", "--skill", "audit", "--skill", "local-seo")
        self.assertEqual(self.installed(self.project, ".agents/skills"), ["audit", "local-seo"])
        self.assertEqual(self.installed(self.project, ".claude/skills"), [])

    def test_global_install_uses_home(self):
        home = Path(self.tmp.name) / "home"
        home.mkdir()
        env = {**os.environ, "HOME": str(home), "USERPROFILE": str(home)}
        run(INSTALLER, "--global", "--skill", "technical-seo", env=env)
        self.assertEqual(self.installed(home, ".claude/skills"), ["technical-seo"])
        self.assertEqual(self.installed(home, ".agents/skills"), ["technical-seo"])

    def test_protects_existing_skills_and_force_replaces_them(self):
        existing = self.project / ".agents/skills/audit"
        existing.mkdir(parents=True)
        (existing / "SKILL.md").write_text("user version\n", encoding="utf-8")
        (existing / "stale.md").write_text("old file\n", encoding="utf-8")

        blocked = run(INSTALLER, self.project, check=False)
        self.assertNotEqual(blocked.returncode, 0)
        self.assertIn("--force", blocked.stderr)
        self.assertEqual((existing / "SKILL.md").read_text(encoding="utf-8"), "user version\n")
        self.assertFalse((self.project / ".claude/skills").exists())

        run(INSTALLER, self.project, "--force")
        self.assertEqual(
            (existing / "SKILL.md").read_text(encoding="utf-8"),
            (SKILLS / "audit/SKILL.md").read_text(encoding="utf-8"),
        )
        self.assertFalse((existing / "stale.md").exists())

    def test_uninstall_removes_only_matching_skills(self):
        run(INSTALLER, self.project, "--skill", "audit", "--skill", "report")
        other = self.project / ".claude/skills/my-own-skill"
        other.mkdir(parents=True)
        (other / "SKILL.md").write_text("---\nname: my-own-skill\ndescription: Mine.\n---\n")
        lookalike = self.project / ".agents/skills/improve"
        lookalike.mkdir(parents=True)
        (lookalike / "SKILL.md").write_text("---\nname: something-else\ndescription: Not ours.\n---\n")

        run(INSTALLER, self.project, "--uninstall")
        self.assertEqual(self.installed(self.project, ".claude/skills"), ["my-own-skill"])
        self.assertEqual(self.installed(self.project, ".agents/skills"), ["improve"])

    def test_rejects_bad_arguments(self):
        cases = [
            [],
            [self.project, "--global"],
            [self.project, "--skill", "not-a-skill"],
            [ROOT],
            [Path(self.tmp.name) / "missing"],
        ]
        for args in cases:
            with self.subTest(args=args):
                result = run(INSTALLER, *args, check=False)
                self.assertEqual(result.returncode, 2, result.stderr)
        self.assertFalse((ROOT / ".claude").exists())

    def test_list_shows_every_skill(self):
        output = run(INSTALLER, "--list").stdout
        for name in SKILL_NAMES:
            self.assertIn(name, output)


class SearchConsoleScriptTests(unittest.TestCase):
    def test_finds_near_page_one_and_low_ctr_rows(self):
        script = SKILLS / "search-console-analysis/scripts/gsc_opportunities.py"
        rows = [
            "Top queries,Clicks,Impressions,CTR,Position",
            "example brand,900,3000,30%,1.2",
            "how to example,40,2000,2%,6.5",
            "example guide,120,1500,8%,7.1",
            "example pricing,5,900,0.56%,12.4",
            "rare query,1,20,5%,8",
        ]
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "Queries.csv"
            path.write_text("\n".join(rows) + "\n", encoding="utf-8")
            output = run(script, path).stdout

        near = output.split("## Low CTR")[0]
        low = output.split("## Low CTR")[1]
        self.assertIn("how to example", near)
        self.assertIn("example pricing", near)
        self.assertNotIn("example brand", near)
        self.assertNotIn("rare query", output)
        self.assertIn("how to example", low)
        self.assertNotIn("example guide", low)


class JsonLdTemplateTests(unittest.TestCase):
    def test_jsonld_starters(self):
        path = SKILLS / "schema-jsonld-generator/assets/templates.json"
        templates = json.loads(path.read_text(encoding="utf-8"))
        kinds = ("Organization", "WebSite", "Article", "BreadcrumbList", "Product", "LocalBusiness", "FAQPage")
        self.assertEqual(set(templates), set(kinds))
        for kind in kinds:
            with self.subTest(kind=kind):
                item = templates[kind]
                self.assertEqual(item["@context"], "https://schema.org")
                self.assertEqual(item["@type"], kind)
                self.assertTrue(item.get("name") or item.get("headline") or item.get("itemListElement") or item.get("mainEntity"))
        self.assertNotIn("potentialAction", templates["WebSite"])
        offer = templates["Product"]["offers"]
        self.assertGreater(float(offer["price"]), 0)
        self.assertTrue(offer["priceCurrency"])
        self.assertTrue(templates["LocalBusiness"]["address"]["streetAddress"])
        positions = [item["position"] for item in templates["BreadcrumbList"]["itemListElement"]]
        self.assertEqual(positions, list(range(1, len(positions) + 1)))
        for question in templates["FAQPage"]["mainEntity"]:
            self.assertEqual(question["@type"], "Question")
            self.assertTrue(question["name"])
            self.assertEqual(question["acceptedAnswer"]["@type"], "Answer")
            self.assertTrue(question["acceptedAnswer"]["text"])


if __name__ == "__main__":
    unittest.main()
