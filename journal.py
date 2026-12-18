"""Store approved Markdown outside the clone. All dates are local calendar dates."""
import argparse
import sys
from datetime import date, timedelta
from pathlib import Path

REPO = Path(__file__).resolve().parent


def storage():
    home = (Path.home() / ".cibse-journal").resolve()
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
    body = body.strip()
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


def review(start, end):
    if end < start:
        raise ValueError("End precedes start.")
    root = storage()
    for path in sorted(root.glob("*.md")):
        weekly = path.stem.startswith("week-")
        try:
            day = date.fromisoformat(path.stem.removeprefix("week-"))
        except ValueError:
            continue
        if path.name != name(day, weekly):
            continue
        if day <= end and day + timedelta(days=6 if weekly else 0) >= start:
            check(path)
            yield path.read_text(encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    save = commands.add_parser("save", help="Append Markdown from UTF-8 stdin")
    save.add_argument("day", type=date.fromisoformat)
    save.add_argument("--weekly", action="store_true")
    read = commands.add_parser("review", help="Read notes overlapping an inclusive date range")
    read.add_argument("start", type=date.fromisoformat)
    read.add_argument("end", type=date.fromisoformat)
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
        else:
            print("\n".join(review(args.start, args.end)) or "No entries found.")
    except (ValueError, OSError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
