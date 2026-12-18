"""Store approved Markdown outside the clone. All dates are local calendar dates."""
import argparse
import re
import sys
from datetime import date, timedelta
from pathlib import Path

REPO = Path(__file__).resolve().parent


def storage():
    home = Path.home().resolve() / ".cibse-journal"
    if home.is_symlink() or home.resolve() != home:
        raise ValueError("Use a private journal directory without links or junctions.")
    if home.is_relative_to(REPO) or any((p / ".git").exists() for p in (home, *home.parents)):
        raise ValueError("Choose a home directory outside Git repositories.")
    return home


def name(day, weekly=False):
    if weekly:
        return f"week-{day - timedelta(days=day.weekday())}.md"
    return f"{day}.md"


def check(path):
    if path.is_symlink() or (path.exists() and
                             (not path.is_file() or path.stat().st_nlink > 1)):
        raise ValueError("Refusing linked or non-regular note.")


def profile():
    path = storage() / "profile.md"
    check(path)
    return path.read_text(encoding="utf-8") if path.exists() else ""


def append(day, weekly, body, *, is_profile=False):
    body = body.replace("\r\n", "\n").replace("\r", "\n").strip()
    if not body:
        raise ValueError("Nothing to save.")
    root = storage()
    root.mkdir(mode=0o700, exist_ok=True)
    path = root / ("profile.md" if is_profile else name(day, weekly))
    check(path)
    title = f"CIBSE Journal – {path.stem.replace('week-', 'week of ')}"
    old = path.read_text(encoding="utf-8") if path.exists() else ""
    if is_profile:
        title = "CIBSE Journal – private profile"
        body = f"## {day} · AI-assisted\n\n{body}"
        duplicate = old.rstrip().endswith("\n" + body)
    else:
        duplicate = f"\n{body}\n" in "\n" + old + "\n"
    if duplicate:
        return f"Already present in {path}"
    prefix = "\n\n---\n\n" if old else f"# {title}\n\n"
    with path.open("a", encoding="utf-8") as note:
        note.write(prefix + body + "\n")
    return f"Saved {path}"


def paths(start, end, weekly=True):
    if end < start:
        raise ValueError("End precedes start.")
    root = storage()
    span = (end - start).days
    if span < 32:
        days = [start + timedelta(days=i) for i in range(span + 1)]
        names = {name(day) for day in days}
        if weekly:
            names.update(name(day, True) for day in days)
        for filename in sorted(names):
            path = root / filename
            if path.exists():
                yield path
        return
    for path in sorted(root.glob("*.md")):
        is_week = path.stem.startswith("week-")
        if is_week and not weekly:
            continue
        try:
            day = date.fromisoformat(path.stem.removeprefix("week-"))
        except ValueError:
            continue
        if path.name != name(day, is_week):
            continue
        if day <= end and (start - day).days <= (6 if is_week else 0):
            yield path


def review(start, end, weekly=True):
    for path in paths(start, end, weekly):
        check(path)
        yield path.read_text(encoding="utf-8")


def handover(start, end, limit=4000):
    """Extract recent open sections. Retain dates, corrections and source names."""
    def latest(path):
        if path.name.startswith("week-"):
            return date.fromisoformat(path.stem[5:]).toordinal() + 6
        return date.fromisoformat(path.stem).toordinal()

    entries = []
    skipped = False
    files = sorted(paths(start, end), key=latest, reverse=True)
    if len(files) > 40:
        skipped = True
    for path in files[:40]:
        check(path)
        text = path.read_text(encoding="utf-8")
        lines = []
        collecting = False
        for line in text.splitlines():
            if re.match(r"^#{1,6}\s|^---\s*$", line):
                collecting = bool(re.fullmatch(r"#+\s+Open for next time\s*", line, re.I))
            elif line.strip() and (collecting or re.match(r"^[-* ]*Correction\b", line, re.I)):
                lines.append(line)
        if not lines:
            continue
        block = path.name + "\n" + "\n".join(lines)
        if len(block) > limit:
            skipped = True
            entries.append(f"{path.name} — read full note for remaining items")
            break
        entries.append(block)
        limit -= len(block) + 2
    if skipped:
        entries.append("Partial handover. Review original notes for omitted items.")
    return "\n\n".join(entries) or "No open sections found in this period."


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    save = commands.add_parser("save", help="Append Markdown from UTF-8 stdin")
    save.add_argument("day", type=date.fromisoformat)
    save.add_argument("--weekly", action="store_true")
    read = commands.add_parser("review", help="Read notes overlapping an inclusive date range")
    read.add_argument("start", type=date.fromisoformat)
    read.add_argument("end", type=date.fromisoformat)
    read.add_argument("--daily-only", action="store_true", help="Exclude overlapping weekly notes")
    resume = commands.add_parser("handover", help="Recent open sections and corrections only")
    resume.add_argument("start", type=date.fromisoformat)
    resume.add_argument("end", type=date.fromisoformat)
    commands.add_parser("profile", help="Read the private profile without changing it")
    update = commands.add_parser("update-profile", help="Append an approved profile update from UTF-8 stdin")
    update.add_argument("day", type=date.fromisoformat)
    args = parser.parse_args()
    try:
        if args.action == "profile":
            print(profile() or "No profile found.")
        elif args.action in ("save", "update-profile"):
            body = sys.stdin.buffer.read().decode("utf-8-sig")
            print(append(args.day, getattr(args, "weekly", False), body,
                         is_profile=args.action == "update-profile"))
        elif args.action == "handover":
            print(handover(args.start, args.end))
        else:
            print("\n".join(review(args.start, args.end, not args.daily_only)) or "No entries found.")
    except (ValueError, OSError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
