"""Local read-cost benchmark. Uses only synthetic data and a disposable home."""
import sys
import tempfile
from datetime import date, timedelta
from pathlib import Path
from statistics import median
from time import perf_counter
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import journal


def measure(label, operation):
    samples = []
    for _ in range(11):
        start = perf_counter()
        content = operation()
        samples.append((perf_counter() - start) * 1000)
    print(f"{label}: median {median(samples):.2f} ms, {len(content.split())} words, "
          f"{len(content.encode())} bytes")


def run():
    start = date(2025, 1, 1)
    with tempfile.TemporaryDirectory() as tmp, patch.object(Path, "home", return_value=Path(tmp)):
        root = journal.storage()
        if root.parent != Path(tmp).resolve():
            raise RuntimeError("Not a disposable home")
        root.mkdir()
        for i in range(365):
            day = start + timedelta(days=i)
            (root / f"{day}.md").write_text(
                f"# CIBSE Journal – {day}\n\n## What I did\n" +
                "I compared the classroom readings with a second logger. " * 12 +
                "\n\n## Open for next time\nCheck retest.\n", encoding="utf-8")
        for span in (1, 7, 30, 365):
            last = start + timedelta(days=span - 1)
            measure(f"{span} days", lambda: "\n".join(journal.review(start, last)))
            if span == 30:
                measure("30-day handover", lambda: journal.handover(start, last))
    for path in ("AGENTS.md", "docs/competences.md"):
        print(path, len((ROOT / path).read_text(encoding="utf-8").split()), "words")


if __name__ == "__main__":
    run()
