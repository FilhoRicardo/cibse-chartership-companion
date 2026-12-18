import unittest
from collections import Counter
from benchmark.score import CODES, baseline, load, score, unique


class BenchmarkTests(unittest.TestCase):
    def test_challenges(self):
        challenge = load("challenge.txt")
        negatives = load("near-misses.txt")
        self.assertEqual(len(challenge), 37)
        self.assertEqual(set(c for c, _ in challenge.values()), {*CODES, "-"})
        self.assertEqual(len(negatives), 20)
        self.assertTrue(all(c == "-" for c, _ in negatives.values()))
        self.assertEqual(len(set(load()) | set(challenge) | set(negatives)), 177)

    def test_corpus(self):
        cases = load()
        counts = Counter(code for code, _ in cases.values())
        self.assertGreaterEqual(len(cases), 120)
        self.assertGreaterEqual(counts["-"], 35)
        self.assertTrue(all(counts[c] >= 5 for c in CODES))
        self.assertEqual(len(set(text.casefold() for _, text in cases.values())), len(cases))
        inputs = {k: text for k, (_, text) in cases.items()}
        self.assertEqual(inputs.keys(), baseline(inputs).keys())

    def test_mismatch_counts_against_precision_and_recall(self):
        result = score(dict(enumerate(["A2", "B1", "C4", "-", "-"])),
                       dict(enumerate(["A2", "D1", "-", "-", "D3"])))
        self.assertEqual(result["precision"], 0.3333)
        self.assertEqual(result["recall"], 0.3333)
        self.assertEqual(result["false_positives"], 2)
        self.assertEqual(result["exact_accuracy"], 0.4)
        self.assertEqual(result["unsupported_rate"], 0.5)

    def test_invalid_predictions(self):
        for predictions in ({}, {"a": "A3"}, {"b": "A2"}, {"a": ["B2"]}):
            with self.assertRaises(ValueError):
                score({"a": "B2"}, predictions)
        with self.assertRaises(ValueError):
            unique([("a", "C2"), ("a", "C3")])

    def test_abstention(self):
        self.assertIsNone(score({"a": "C4"}, {"a": "-"})["precision"])
