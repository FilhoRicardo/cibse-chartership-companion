import csv
import io
import json
import os
import subprocess
import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path
from unittest.mock import patch

import evidence as ev
import journal


def row(**changes):
    return dict(dict(id="library-reset", revision=1, date="2026-03-10", project="Library",
                     action="I checked the sensors.", reason="The trends matched exactly.",
                     outcome="Pending", source="Test sheet 1", codes=["B2"],
                     status="suggested", next="Check the retest."), **changes)


class EvidenceTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name)
        mock_home = patch.object(Path, "home", return_value=self.home)
        mock_home.start()
        self.addCleanup(mock_home.stop)

    def test_latest_precedes_period_filter(self):
        ev.write([row()])
        ev.write([row(revision=2, date="2026-02-28", status="confirmed", codes=["B3"])], True)
        self.assertEqual(ev.select(ev.read(), date(2026, 3, 1), date.max), [])
        records = ev.select(ev.read(), date.min, date.max)
        report = list(ev.summary(records))
        self.assertEqual(len(report), 17)
        self.assertIn("B3 | 1 confirmed", report[4])
        self.assertIn("none recorded", report[3])
        ev.write([row(revision=3, status="withdrawn", codes=[], action="Colleague owned this")])
        self.assertEqual(ev.select(ev.read(), date.min, date.max), [])
        self.assertEqual(len(ev.read()), 3)

    def test_confirm_explicit_and_complete(self):
        for changes in (dict(codes=[]), dict(reason=""), dict(source="")):
            with self.assertRaises(ValueError):
                ev.write([row(status="confirmed", **changes)], True)
        with self.assertRaises(ValueError):
            ev.write([row(status="confirmed")])
        self.assertEqual(ev.read(), [])

    def test_input_validation(self):
        for changes in (dict(revision=True), dict(revision=0), dict(date="2026-02-30"),
                        dict(codes=["A3"]), dict(codes=["B3", "B3"]), dict(status="withdrawn"),
                        dict(id="../public"), dict(source="multiple\nlines"), dict(role="owner")):
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                ev.decode(json.dumps([row(**changes)]))
        with self.assertRaises(ValueError):
            ev.decode('[{"id":1,"id":2}]')

    def test_retry_and_conflict(self):
        self.assertEqual(ev.write([row()]), 1)
        self.assertEqual(ev.write([row()]), 0)
        with self.assertRaises(ValueError):
            ev.write([row(id="new"), row(reason="Conflict")])
        with self.assertRaises(ValueError):
            ev.write([row(), row()])
        self.assertEqual(ev.read(), [row()])

    def test_failed_replace_and_lock(self):
        ev.write([row()])
        with patch.object(ev.os, "replace", side_effect=OSError), self.assertRaises(OSError):
            ev.write([row(revision=2)])
        self.assertEqual([p.name for p in journal.storage().iterdir()], ["evidence.json"])
        with ev.locked(journal.storage()), self.assertRaises(ValueError):
            ev.write([row(revision=2)])
        self.assertEqual(ev.read(), [row()])

    def test_corruption_stops_update(self):
        ev.write([row()])
        path = journal.storage() / "evidence.json"
        path.write_text("[", encoding="utf-8")
        with self.assertRaises(ValueError):
            ev.write([row()])
        self.assertEqual(path.read_text(encoding="utf-8"), "[")

    def test_mapped_notion(self):
        stream = io.StringIO()
        out = csv.DictWriter(stream, fieldnames=ev.FIELDS)
        out.writeheader()
        out.writerow(row(codes="B2, D2", project="Clinic, phase 2"))
        stream.seek(0)
        self.assertEqual(ev.notion_rows(stream), [row(codes=["B2", "D2"], project="Clinic, phase 2")])
        self.assertFalse(journal.storage().exists())
        with self.assertRaises(ValueError):
            ev.notion_rows(io.StringIO("unknown,header\none,two"))

    def test_private_cli(self):
        def run(*args, body=""):
            proc = subprocess.run([sys.executable, "-X", "utf8", "evidence.py", *args],
                                  cwd=journal.REPO, env=dict(os.environ, HOME=str(self.home),
                                  USERPROFILE=str(self.home)), input=body.encode(), capture_output=True)
            self.assertEqual(proc.returncode, 0, proc.stderr)
            return proc.stdout.decode()
        record = row(project="Café")
        run("update", body=json.dumps([record]))
        self.assertEqual(json.loads(run("history", record["id"])), [record])
        dates = ("2026-03-01", "2026-03-31")
        self.assertEqual(json.loads(run("list", *dates)), [record])
        self.assertIn("B2 | 0 confirmed | 1 suggested", run("summary", *dates))
        self.assertEqual(json.loads(run("brief", *dates))["recent"], [record])
        self.assertEqual(list(journal.review(date.min, date.max)), [])
        self.assertEqual(journal.profile(), "")

    def test_returning_engineer(self):
        day = date(2026, 3, 10)
        journal.append(day, False, "Controls engineer. Friday reviews.", is_profile=True)
        journal.append(day, False, "## Open for next time\nWho tested the controls?")
        journal.append(day, True, "Correction — my colleague tested the controls.")
        ev.write([row(status="confirmed")], approve=True)
        ev.write([row(revision=2, status="withdrawn", codes=[], action="I did not own this.")])
        ev.write([row(id="new-brief", action="I defined night hours.", codes=["B1"])])
        for start, end in [(day, day), (date(2026, 3, 9), date(2026, 3, 15)),
                           (date(2026, 3, 1), date(2026, 3, 31))]:
            output = ev.brief(start, end)
            self.assertEqual(output["decisions"], 1)
            self.assertNotIn("library-reset", str(output))
            self.assertNotIn("Friday reviews", str(output))
            self.assertNotIn("tested the controls", str(output))
            self.assertIn("B1 | 0 confirmed | 1 suggested", output["summary"][2])
            self.assertIn("B2 | 0 confirmed | 0 suggested", output["summary"][3])
            context = ev.brief(start, end, with_notes=True, with_profile=True)
            self.assertIn("Friday reviews", context["profile_excerpt"])
            self.assertIn("my colleague", context["handover"])

    def test_large_brief_discloses_truncation(self):
        journal.append(date.today(), False, "A" * 2500, is_profile=True)
        ev.write([row(id=f"work-{i}", reason="R" * 700) for i in range(50)])
        out = ev.brief(date.min, date.max, with_profile=True)
        self.assertTrue(out["earlier_profile_text_omitted"])
        self.assertLessEqual(len(json.dumps(out["recent"])), 6020)
        self.assertGreater(out["details_omitted"], 0)
        self.assertEqual(len(out["recent"]) + out["details_omitted"], 50)
        self.assertIn("50 suggested", out["summary"][3])

    def test_documented_example(self):
        guide = (journal.REPO / "docs/evidence.md").read_text(encoding="utf-8")
        records = ev.decode(guide.split("```json")[1].split("```")[0])
        self.assertEqual(ev.write(records), 1)
        self.assertEqual(ev.read()[0]["status"], "suggested")

    def test_browser_prompt_matches_current_guide(self):
        guide = (journal.REPO / "docs/competences.md").read_text(encoding="utf-8")
        page = (journal.REPO / "progress.html").read_text(encoding="utf-8")
        prompts = json.loads(page.split("const codeGuide=")[1].split(";\n")[0])
        self.assertEqual(len(prompts.splitlines()), len(ev.CODES))
        for code in ev.CODES:
            question, = [line.split("|")[2].strip() for line in guide.splitlines()
                         if line.startswith(f"| {code} |")]
            self.assertIn(f"{code} {question}", prompts.splitlines())

    def test_reject_broken_csv_history(self):
        data = io.StringIO()
        writer = csv.DictWriter(data, fieldnames=ev.FIELDS)
        writer.writeheader()
        writer.writerow(row(codes="B2", revision=2))
        data.seek(0)
        with self.assertRaises(ValueError):
            ev.notion_rows(data)
