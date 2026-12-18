"""Evaluate single primary competence suggestions on synthetic inputs."""
import argparse
import hashlib
import json
import re
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
CODES = "A1 A2 B1 B2 B3 C1 C2 C3 C4 D1 D2 D3 E1 E2 E3 E4 E5".split()


def load(filename="cases.txt"):
    items = {}
    for line in (HERE / filename).read_text(encoding="utf-8").splitlines():
        code, text = line.split("|")
        key = hashlib.sha256(text.encode()).hexdigest()[:10]
        if not text.strip() or code not in [*CODES, "-"] or key in items:
            raise ValueError(f"Invalid or duplicate case {key}")
        items[key] = (code, text)
    return dict(sorted(items.items()))


def words(text):
    return set(re.findall(r"[a-z]{4,}", text.lower())) - {
        "what", "from", "with", "that", "were", "this", "after", "have", "when"}


def baseline(inputs):
    guide = (HERE.parent / "docs/competences.md").read_text(encoding="utf-8")
    keys = {c: words(row) for c, row in re.findall(r"^\| ([A-E]\d) \| (.*)$", guide, re.M)}
    result = {}
    for key, text in inputs.items():
        hits = Counter({c: len(words(text) & keys[c]) for c in CODES})
        first, second = hits.most_common(2)
        result[key] = first[0] if first[1] > second[1] else "-"
    return result


def score(expected, predicted):
    if not isinstance(predicted, dict) or set(expected) != set(predicted):
        raise ValueError("Supply exactly one result per case ID")
    if any(v not in [*CODES, "-"] for v in predicted.values()):
        raise ValueError("Use one valid code or '-' per case")
    pairs = [(value, predicted[k]) for k, value in expected.items()]
    tp = sum(a == b != "-" for a, b in pairs)
    fp = sum(a != b and b != "-" for a, b in pairs)
    fn = sum(a != b and a != "-" for a, b in pairs)
    negatives = sum(a == "-" for a, b in pairs)
    unsupported = sum(a == "-" != b for a, b in pairs)

    def ratio(n, d):
        return round(n / d, 4) if d else None

    return dict(cases=len(pairs), correct_mappings=tp, false_positives=fp, missed=fn,
                precision=ratio(tp, tp + fp), recall=ratio(tp, tp + fn),
                exact_accuracy=ratio(len(pairs) - fn - unsupported, len(pairs)),
                negatives=negatives, unsupported=unsupported,
                unsupported_rate=ratio(unsupported, negatives),
                errors={k: [a, predicted[k]] for k, a in expected.items() if a != predicted[k]})


def unique(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("Duplicate case ID")
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["export", "baseline", "score"])
    parser.add_argument("file", nargs="?", type=Path)
    parser.add_argument("--errors", action="store_true")
    parser.add_argument("--challenge", action="store_true")
    args = parser.parse_args()
    cases = load("challenge.txt" if args.challenge else "cases.txt")
    inputs = {k: text for k, (_, text) in cases.items()}
    if args.mode == "export":
        print(json.dumps(inputs, indent=2))
    else:
        if args.mode == "score":
            if not args.file:
                parser.error("Supply predictions.json")
            predictions = json.loads(args.file.read_text(encoding="utf-8-sig"), object_pairs_hook=unique)
        else:
            predictions = baseline(inputs)
        result = score({k: c for k, (c, _) in cases.items()}, predictions)
        if not args.errors:
            del result["errors"]
        print(json.dumps(result, indent=2))
