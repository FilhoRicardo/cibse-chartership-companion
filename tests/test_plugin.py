import io
import json
import posixpath
import re
import unittest
from zipfile import ZipFile

from build_plugin import ROOT, OUTPUTS, build


class PluginTests(unittest.TestCase):
    def test_release_archives(self):
        skills = {"start", "journal", "grill-me", "notion", "review", "develop",
                  "report", "interview"}
        common = {f"skills/{skill}/SKILL.md" for skill in skills}
        common.update({"docs/filing.md", "docs/competences.md", "docs/route.md", "docs/connect.md",
                   "docs/journey.md", "docs/workspace.md", "LICENSE"})
        version = json.loads((ROOT / ".codex-plugin/plugin.json").read_bytes())["version"]
        for host in ("portable", "codex", "claude", "chatgpt"):
            buffer = io.BytesIO()
            build(buffer, host)
            with self.subTest(host=host), ZipFile(buffer) as archive:
                self.assertIsNone(archive.testzip())
                expected = {"README.md"}
                if host == "chatgpt":
                    expected = {"plugin.json"}
                    data = json.loads(archive.read("plugin.json"))
                    self.assertEqual(data["name"], "cibse")
                    self.assertEqual(data["version"], version)
                    self.assertEqual(data["extensions"]["com.openai"]["interface"]["displayName"],
                                     "CIBSE Chartership Companion")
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
                        self.assertEqual(manifest["version"], version)
                        if target == "codex":
                            self.assertEqual(manifest["skills"], "./skills/")
                expected.update(prefix + name for name in common)
                self.assertCountEqual(archive.namelist(), expected)
                guide = (ROOT / "docs/plugin.md").read_text("utf8")
                if host != "chatgpt":
                    self.assertEqual(archive.read("README.md").decode(), guide)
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
                    self.assertEqual(content, (ROOT / name).read_text("utf8").encode())
                    if name.endswith(".md"):
                        for link in re.findall(r"\]\(([^)]+)\)", content.decode()):
                            if not link.startswith("https://"):
                                target = posixpath.normpath(posixpath.join(posixpath.dirname(path), link))
                                self.assertIn(target, expected, path)

    def test_downloads(self):
        version = json.loads((ROOT / ".codex-plugin/plugin.json").read_bytes())["version"]
        for page in ("README.md", "docs/install.md"):
            path = ROOT / page
            links = re.findall(r"\[!\[Download [^]]+\]\(([^)]+)\)\]\(([^)]+)\)", path.read_text("utf8"))
            self.assertEqual(len(links), 3)
            for host in ("chatgpt", "claude", "codex"):
                asset = OUTPUTS[host]
                button, = [img for img, url in links if url.endswith(f"/download/v{version}/{asset}")]
                self.assertTrue((path.parent / button).is_file())

    def test_unknown_host(self):
        with self.assertRaises(ValueError):
            build(io.BytesIO(), "unknown")
