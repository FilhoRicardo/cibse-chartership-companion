import io
import json
import posixpath
import re
import unittest
from zipfile import ZipFile

from build_plugin import ROOT, build


class PluginTests(unittest.TestCase):
    def test_release_archives(self):
        skills = {"start", "journal", "grill-me", "notion", "review", "develop",
                  "report", "interview"}
        common = {f"skills/{skill}/SKILL.md" for skill in skills}
        common.update({"docs/filing.md", "docs/competences.md", "docs/route.md", "docs/connect.md",
                   "docs/journey.md", "docs/workspace.md", "LICENSE"})
        for host in ("portable", "codex", "claude"):
            buffer = io.BytesIO()
            build(buffer, host)
            with self.subTest(host=host), ZipFile(buffer) as archive:
                self.assertIsNone(archive.testzip())
                expected = {"README.md"}
                prefix = ""
                if host == "codex":
                    market = ".agents/plugins/marketplace.json"
                    expected.add(market)
                    data = json.loads(archive.read(market))
                    entry, = data["plugins"]
                    self.assertEqual(data["name"], "chartership-tools")
                    self.assertEqual(entry["name"], "cibse")
                    self.assertEqual(entry["source"], {"source": "local", "path": "./plugins/cibse"})
                    prefix = "plugins/cibse/"
                for target in ("codex", "claude"):
                    if host in ("portable", target):
                        path = prefix + f".{target}-plugin/plugin.json"
                        expected.add(path)
                        manifest = json.loads(archive.read(path))
                        self.assertEqual(manifest["name"], "cibse")
                        self.assertEqual(manifest["version"], "0.3.0")
                        if target == "codex":
                            self.assertEqual(manifest["skills"], "./skills/")
                expected.update(prefix + name for name in common)
                self.assertCountEqual(archive.namelist(), expected)
                guide = archive.read("README.md").decode()
                for skill in skills:
                    content = archive.read(f"{prefix}skills/{skill}/SKILL.md").decode()
                    self.assertEqual(content.splitlines()[:2], ["---", f"name: {skill}"])
                    self.assertIn(f"/cibse:{skill}", guide)
                    # Direct entry into any skill must reach onboarding inside the installed plugin.
                    self.assertIn("](../../docs/journey.md)", content)
                for guide_path in ("docs/journey.md", "docs/connect.md", "docs/workspace.md"):
                    self.assertIn(prefix + guide_path, archive.namelist())
                for name in common:
                    path = prefix + name
                    content = archive.read(path)
                    self.assertEqual(content, (ROOT / name).read_bytes())
                    if name.endswith(".md"):
                        for link in re.findall(r"\]\(([^)]+)\)", content.decode()):
                            if not link.startswith("https://"):
                                target = posixpath.normpath(posixpath.join(posixpath.dirname(path), link))
                                self.assertIn(target, expected, path)

    def test_unknown_host(self):
        with self.assertRaises(ValueError):
            build(io.BytesIO(), "unknown")
