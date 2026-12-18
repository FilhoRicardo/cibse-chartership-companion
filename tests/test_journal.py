import re
import tempfile
import unittest
from datetime import date
from pathlib import Path
from unittest.mock import patch

import journal


class JournalTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name)
        mock_home = patch.object(Path, "home", return_value=self.home)
        mock_home.start()
        self.addCleanup(mock_home.stop)
        self.day = date(2026, 1, 1)

    def test_repeat_and_correction(self):
        for text in ["AI-assisted · Gauge check", "Correction — pending", "AI-assisted · Gauge check"]:
            journal.append(self.day, False, text)
        note, = journal.review(self.day, self.day)
        self.assertEqual(note.count("Gauge check"), 1)
        self.assertIn("Correction — pending", note)
        self.assertEqual(note.count("# CIBSE Journal"), 1)

    def test_windows_retry(self):
        body = "## What I did\r\nI reviewed a record.\r\n"
        journal.append(self.day, False, body)
        journal.append(self.day, False, body)
        note, = journal.review(self.day, self.day)
        self.assertEqual(note.count("I reviewed a record."), 1)
        self.assertNotIn(b"\r\r\n", (journal.storage() / journal.name(self.day)).read_bytes())

    def test_redirected_home(self):
        with patch.object(Path, "is_symlink", return_value=True):
            with self.assertRaises(ValueError):
                journal.append(self.day, False, "private")
        self.assertEqual(list(self.home.iterdir()), [])

    def test_cross_year_week(self):
        journal.append(self.day, True, "Weekly review")
        journal.append(date(2025, 12, 31), True, "Earlier detail")
        journal.append(self.day, False, "Daily note")
        notes = list(journal.review(self.day, self.day))
        self.assertEqual(len(notes), 2)
        self.assertIn("week of 2025-12-29", notes[1])
        self.assertIn("Earlier detail", notes[1])
        self.assertEqual(list(journal.review(date(2026, 1, 5), date(2026, 1, 6))), [])

    def test_no_write_on_read(self):
        self.assertEqual(list(journal.review(self.day, self.day)), [])
        self.assertFalse(journal.storage().exists())

    def test_git_home(self):
        (self.home / ".git").mkdir()
        with self.assertRaises(ValueError):
            journal.append(self.day, False, "private")

    def test_inside_clone(self):
        with patch.object(journal, "REPO", self.home.resolve()):
            with self.assertRaises(ValueError):
                journal.append(self.day, False, "private")

    def test_empty(self):
        with self.assertRaises(ValueError):
            journal.append(self.day, False, "  ")

    def test_short_review_avoids_directory_scan(self):
        journal.append(self.day, True, "Weekly only")
        with patch.object(Path, "glob", side_effect=AssertionError):
            self.assertEqual(list(journal.review(self.day, self.day, False)), [])
            self.assertEqual(len(list(journal.review(self.day, self.day))), 1)

    def test_handover_scopes_and_updates(self):
        journal.append(self.day, False, "## What I did\nPrivate detail\n## Open for next time\nCheck retest")
        journal.append(self.day, False, "Correction — vendor retested\n## Open for next time\nClosed")
        journal.append(self.day, False, "## Open for next time\nHidden", is_profile=True)
        output = journal.handover(self.day, self.day)
        self.assertIn("Check retest", output)
        self.assertIn("vendor retested", output)
        self.assertIn("Closed", output)
        self.assertNotIn("Private detail", output)
        self.assertNotIn("Hidden", output)
        self.assertIn("Partial", journal.handover(self.day, self.day, 5))

    def test_boundary_dates(self):
        for day in (date.min, date.max):
            journal.append(day, True, "test")
            self.assertEqual(len(list(journal.review(day, day))), 1)
        self.assertEqual(len(list(journal.review(date.min, date.max))), 2)

    def test_invalid_range(self):
        with self.assertRaises(ValueError):
            list(journal.review(self.day, date(2025, 1, 1)))

    def test_ignore_unrelated_files(self):
        journal.storage().mkdir()
        (journal.storage() / "memory.md").write_text("private", encoding="utf-8")
        self.assertEqual(list(journal.review(self.day, self.day)), [])

    def test_profile_is_independent(self):
        self.assertEqual(journal.profile(), "")
        self.assertFalse(journal.storage().exists())
        journal.append(self.day, False, "Tested gauge")
        self.assertEqual(journal.profile(), "")
        journal.append(self.day, False, "Weekly reviews", is_profile=True)
        notes, = journal.review(self.day, self.day)
        self.assertNotIn("Weekly reviews", notes)
        self.assertNotIn("Tested gauge", journal.profile())

    def test_profile_corrections_and_retries(self):
        for value in ["Daily", "Weekly", "Weekly", "Daily"]:
            journal.append(self.day, False, value, is_profile=True)
        history = journal.profile()
        self.assertEqual(history.count("Daily"), 2)
        self.assertEqual(history.count("Weekly"), 1)
        self.assertTrue(history.strip().endswith("Daily"))
        self.assertEqual(history.count("2026-01-01 · AI-assisted"), 3)

    def test_profile_refuses_linked_files(self):
        journal.storage().mkdir()
        target = self.home / "other.md"
        target.write_text("unchanged", encoding="utf-8")
        (journal.storage() / "profile.md").hardlink_to(target)
        with self.assertRaises(ValueError):
            journal.profile()
        with self.assertRaises(ValueError):
            journal.append(self.day, False, "Weekly", is_profile=True)
        self.assertEqual(target.read_text(encoding="utf-8"), "unchanged")


class GuideTests(unittest.TestCase):
    def test_skill_entrypoints(self):
        for host in (".claude", ".agents"):
            path = journal.REPO / host / "skills/cibse-journal/SKILL.md"
            text = path.read_text(encoding="utf-8")
            self.assertIn("name: cibse-journal", text)
            targets = {(path.parent / link).resolve()
                       for link in re.findall(r"\]\(([^)]+)\)", text)}
            self.assertEqual(targets, {journal.REPO / "AGENTS.md",
                                       journal.REPO / "docs/competences.md"})

    def test_codes(self):
        text = (journal.REPO / "docs/competences.md").read_text(encoding="utf-8")
        codes = re.findall(r"^\| ([A-E]\d) \|", text, re.M)
        self.assertEqual(codes, "A1 A2 B1 B2 B3 C1 C2 C3 C4 D1 D2 D3 E1 E2 E3 E4 E5".split())

    def test_guide_links(self):
        for folder in ("", "docs", "examples"):
            for path in (journal.REPO / folder).glob("*.md"):
                for link in re.findall(r"\]\(([^)]+)\)", path.read_text(encoding="utf-8")):
                    if not link.startswith("https://"):
                        self.assertTrue((path.parent / link).is_file(), link)
