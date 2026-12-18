"""Versioned private evidence. The latest revision replaces the whole decision."""
import argparse
import csv
import json
import os
import re
import sys
import tempfile
from contextlib import contextmanager
from datetime import date
from pathlib import Path

from journal import check, handover, profile, storage

CODES = "A1 A2 B1 B2 B3 C1 C2 C3 C4 D1 D2 D3 E1 E2 E3 E4 E5".split()
FIELDS = "id revision date project action reason outcome source codes status next".split()
STATES = ("suggested", "confirmed", "withdrawn")


def validate(item):
    if not isinstance(item, dict) or set(item) != set(FIELDS):
        raise ValueError(f"Expected fields: {', '.join(FIELDS)}")
    for field in set(FIELDS) - {"revision", "codes"}:
        text = item[field]
        if (not isinstance(text, str) or len(text) > 800 or text != text.strip()
                or not text.isprintable()):
            raise ValueError(f"Expected a single trimmed line of at most 800 characters for {field}")
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,59}", item["id"]):
        raise ValueError("Use lowercase letters, digits and hyphens in the decision ID")
    if type(item["revision"]) is not int or not 1 <= item["revision"] <= 999999:
        raise ValueError("Invalid revision")
    if not re.fullmatch(r"\d{4}-\d\d-\d\d", item["date"]):
        raise ValueError("Use YYYY-MM-DD")
    date.fromisoformat(item["date"])
    codes = item["codes"]
    if (not isinstance(codes, list) or any(c not in CODES for c in codes)
            or len(codes) != len(set(codes))):
        raise ValueError("Expected distinct MCIBSE codes")
    if item["status"] not in STATES:
        raise ValueError("Invalid status")
    if not item["project"] or not item["action"]:
        raise ValueError("Include a project alias and a personal action or withdrawal reason")
    if item["status"] == "confirmed" and not (codes and item["source"] and item["reason"]):
        raise ValueError("Confirmation needs codes, a rationale and a checked source pointer")
    if item["status"] == "withdrawn" and codes:
        raise ValueError("Withdrawn decisions cannot carry codes")


def distinct(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("Repeated JSON key")
    return result


def decode(text):
    rows = json.loads(text, object_pairs_hook=distinct)
    if not isinstance(rows, list):
        raise ValueError("Expected a JSON array")
    for n, item in enumerate(rows, 1):
        try:
            validate(item)
        except ValueError as exc:
            raise ValueError(f"Row {n}: {exc}") from exc
    return rows


def latest(history):
    result = {}
    for item in history:
        previous = result.get(item["id"], {})
        if item["revision"] != previous.get("revision", 0) + 1:
            raise ValueError("Conflicting or missing revision. Read current records before editing.")
        result[item["id"]] = item
    return result


def read():
    path = storage() / "evidence.json"
    check(path)
    rows = decode(path.read_text(encoding="utf-8")) if path.exists() else []
    latest(rows)
    return rows


@contextmanager
def locked(root):
    lock = root / ".evidence.lock"
    try:
        lock.touch(mode=0o600, exist_ok=False)
    except FileExistsError:
        raise ValueError("Evidence busy. Check for an active writer before clearing a stale lock.") from None
    try:
        yield
    finally:
        lock.unlink()


def write(rows, approve=False):
    if not rows:
        raise ValueError("No updates supplied")
    for row in rows:
        validate(row)
    if len({r["id"] for r in rows}) != len(rows):
        raise ValueError("Send one revision per decision per update")
    root = storage()
    root.mkdir(mode=0o700, exist_ok=True)
    with locked(root):
        history = read()
        current = latest(history)
        changes = [r for r in rows if current.get(r["id"]) != r]
        if not changes:
            return 0
        if not approve and any(r["status"] == "confirmed" for r in changes):
            raise ValueError("Explicit user confirmation required. Use --confirmed-by-user only after review.")
        history.extend(changes)
        latest(history)
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=root,
                                         delete=False) as out:
            temporary = Path(out.name)
            try:
                json.dump(history, out, ensure_ascii=False, indent=2)
                out.flush()
                os.fsync(out.fileno())
            except BaseException:
                out.close()
                temporary.unlink(missing_ok=True)
                raise
        try:
            os.replace(temporary, root / "evidence.json")
        finally:
            temporary.unlink(missing_ok=True)
        return len(changes)


def select(history, start, end):
    if start > end:
        raise ValueError("End precedes start")
    return sorted((r for r in latest(history).values() if r["status"] != "withdrawn"
                   and start <= date.fromisoformat(r["date"]) <= end),
                  key=lambda r: (r["date"], r["id"]), reverse=True)


def summary(rows):
    for code in CODES:
        matching = [r for r in rows if code in r["codes"]]
        confirmed = [r for r in matching if r["status"] == "confirmed"]
        sample = next(iter(confirmed or matching), None)
        pointer = f'{sample["date"]} {sample["id"]}' if sample else "none recorded"
        yield f"{code} | {len(confirmed)} confirmed | {len(matching)-len(confirmed)} suggested | {pointer}"


def brief(start, end, *, with_profile=False, with_notes=False):
    """Return a bounded JSON context without mixing optional private sources."""
    rows = select(read(), start, end)
    result = {
        "period": [start.isoformat(), end.isoformat()],
        "decisions": len(rows),
        "summary": list(summary(rows)),
        "recent": [],
    }
    remaining = 6000
    for row in rows:
        size = len(json.dumps(row, ensure_ascii=False)) + 1
        if size > remaining:
            break
        remaining -= size
        result["recent"].append(row)
    result["details_omitted"] = len(rows) - len(result["recent"])
    if with_notes:
        result["handover"] = handover(start, end)
        result["handover_scope"] = "Open sections and corrections. Check dates in overlapping weeks."
    if with_profile:
        text = profile()
        result["profile_excerpt"] = text[-2000:]
        result["earlier_profile_text_omitted"] = len(text) > 2000
    return result


def notion_rows(stream):
    reader = csv.DictReader(stream, strict=True)
    if not reader.fieldnames or set(reader.fieldnames) != set(FIELDS) or len(reader.fieldnames) != len(FIELDS):
        raise ValueError("Map the CSV headers to the documented evidence fields first")
    rows = []
    for n, item in enumerate(reader, 2):
        if None in item or None in item.values():
            raise ValueError(f"Wrong column count on row {n}")
        if not re.fullmatch(r"[1-9][0-9]{0,5}", item["revision"]):
            raise ValueError(f"Invalid revision on row {n}")
        item["revision"] = int(item["revision"])
        item["codes"] = [s.strip() for s in item["codes"].split(",") if s.strip()]
        validate(item)
        rows.append(item)
    latest(rows)
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    update = commands.add_parser("update", help="Apply a JSON array from UTF-8 stdin")
    update.add_argument("--confirmed-by-user", action="store_true")
    commands.add_parser("from-csv", help="Convert a mapped private Notion CSV from stdin to JSON, no save")
    history = commands.add_parser("history", help="Read revisions for one decision")
    history.add_argument("id")
    for command in ("list", "summary", "brief"):
        p = commands.add_parser(command)
        p.add_argument("start", type=date.fromisoformat)
        p.add_argument("end", type=date.fromisoformat)
        if command == "brief":
            p.add_argument("--with-profile", action="store_true", help="Include approved recent profile text")
            p.add_argument("--with-notes", action="store_true", help="Include open items from approved Markdown")
    args = parser.parse_args()
    try:
        if args.action == "update":
            count = write(decode(sys.stdin.buffer.read().decode("utf-8-sig")), args.confirmed_by_user)
            print(f"{count} decision(s) updated")
            return
        if args.action == "from-csv":
            sys.stdin.reconfigure(encoding="utf-8-sig", newline="")
            result = notion_rows(sys.stdin)
        elif args.action == "history":
            result = [row for row in read() if row["id"] == args.id]
        elif args.action == "brief":
            result = brief(args.start, args.end, with_profile=args.with_profile, with_notes=args.with_notes)
        else:
            result = select(read(), args.start, args.end)
            if args.action == "summary":
                print("\n".join(summary(result)))
                return
        print(json.dumps(result, ensure_ascii=False, separators=(",", ":")))
    except (ValueError, OSError, csv.Error) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
