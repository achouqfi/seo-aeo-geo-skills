"""Offline checks for skill packaging and illustrative JSON-LD templates."""
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"


class SkillPackagingTests(unittest.TestCase):
    def test_skill_frontmatter_and_resources(self):
        folders = sorted(p for p in SKILLS.iterdir() if p.is_dir())
        self.assertTrue(folders)
        names = set()
        for folder in folders:
            with self.subTest(skill=folder.name):
                text = (folder / "SKILL.md").read_text(encoding="utf-8")
                match = re.match(
                    r"---\nname: ([a-z0-9-]+)\ndescription: ([^\n]+)\n---\n",
                    text,
                )
                self.assertIsNotNone(match, "Missing expected frontmatter")
                name, description = match.groups()
                self.assertEqual(name, folder.name)
                self.assertLessEqual(len(name), 64)
                self.assertRegex(name, r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
                self.assertTrue(description.strip())
                self.assertLessEqual(len(description), 1024)
                self.assertNotIn(name, names)
                names.add(name)
                for target in re.findall(r"\]\(([^)]+)\)", text):
                    if urlparse(target).scheme or target.startswith("#"):
                        continue
                    resource = (folder / target.split("#")[0]).resolve()
                    self.assertTrue(resource.is_relative_to(folder.resolve()))
                    self.assertTrue(resource.is_file(), f"Missing resource: {target}")

    def test_project_command_skills_are_available(self):
        expected = {"audit", "report", "improve"}
        for name in expected:
            with self.subTest(skill=name):
                text = (SKILLS / name / "SKILL.md").read_text(encoding="utf-8")
                self.assertIn(f"name: {name}\n", text)
                self.assertIn("## ", text)

    def test_project_installer_populates_both_tool_directories(self):
        installer = ROOT / "scripts/install_project_skills.py"
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp) / "project"
            project.mkdir()
            subprocess.run(
                [sys.executable, str(installer), str(project)],
                check=True,
                capture_output=True,
                text=True,
            )
            for base in (".agents/skills", ".claude/skills"):
                for name in ("audit", "report", "improve"):
                    self.assertTrue((project / base / name / "SKILL.md").is_file())

    def test_project_installer_protects_existing_skills_and_supports_updates(self):
        installer = ROOT / "scripts/install_project_skills.py"
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp) / "project"
            existing = project / ".agents/skills/audit"
            existing.mkdir(parents=True)
            skill_file = existing / "SKILL.md"
            skill_file.write_text("user version\n", encoding="utf-8")

            blocked = subprocess.run(
                [sys.executable, str(installer), str(project)],
                capture_output=True,
                text=True,
            )
            self.assertNotEqual(blocked.returncode, 0)
            self.assertEqual(skill_file.read_text(encoding="utf-8"), "user version\n")

            subprocess.run(
                [sys.executable, str(installer), str(project), "--force"],
                check=True,
                capture_output=True,
                text=True,
            )
            self.assertEqual(
                skill_file.read_text(encoding="utf-8"),
                (SKILLS / "audit/SKILL.md").read_text(encoding="utf-8"),
            )

    def test_marketplace_points_to_matching_plugin(self):
        market = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
        plugin = json.loads((ROOT / ".claude-plugin/plugin.json").read_text())
        entries = market["plugins"]
        self.assertEqual(len(entries), 1)
        self.assertEqual(entries[0]["name"], plugin["name"])
        self.assertEqual((ROOT / entries[0]["source"]).resolve(), ROOT)

    def test_jsonld_starters(self):
        path = SKILLS / "schema-jsonld-generator/assets/templates.json"
        templates = json.loads(path.read_text(encoding="utf-8"))
        for kind in ("Organization", "Article", "FAQPage", "Product"):
            with self.subTest(kind=kind):
                item = templates[kind]
                self.assertEqual(item["@context"], "https://schema.org")
                self.assertEqual(item["@type"], kind)
        self.assertTrue(templates["Organization"]["name"])
        self.assertTrue(templates["Article"]["headline"])
        self.assertTrue(templates["Product"]["name"])
        questions = templates["FAQPage"]["mainEntity"]
        self.assertTrue(questions)
        for question in questions:
            self.assertEqual(question["@type"], "Question")
            self.assertTrue(question["name"])
            answer = question["acceptedAnswer"]
            self.assertEqual(answer["@type"], "Answer")
            self.assertTrue(answer["text"])


if __name__ == "__main__":
    unittest.main()
