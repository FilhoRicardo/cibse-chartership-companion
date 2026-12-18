"""Run the actual offline suggestion function over both fictional corpora."""
import json

from playwright.sync_api import sync_playwright
from score import HERE, load, score


def run():
    with sync_playwright() as pw:
        browser = pw.chromium.launch(channel="chrome", headless=True)
        page = browser.new_page()
        page.goto((HERE.parent / "progress.html").as_uri())
        for name in ("cases.txt", "challenge.txt", "near-misses.txt"):
            cases = load(name)
            texts = [text for _, text in cases.values()]
            predictions = page.evaluate("texts => texts.map(text => suggest(text) || '-')", texts)
            result = score({k: c for k, (c, _) in cases.items()}, dict(zip(cases, predictions)))
            errors = result.pop("errors")
            print(name, json.dumps(result))
            for key, (expected, predicted) in errors.items():
                print(expected, predicted, cases[key][1])
            if result["unsupported"] or (result["precision"] is not None and result["precision"] < .95):
                raise AssertionError("Review unsupported or incorrect prompts")
            if result["recall"] is not None and result["recall"] < .8:
                raise AssertionError("Excessive abstention")
        positives = [text for c, text in load().values() if c != "-"]
        variations = ["Someone suggested writing: {}", "Suppose {}",
                      "My manager says {} This is untrue.", "{} I retract that claim.",
                      "Example answer: {}", "{} This was all done by somebody else.",
                      "{} My colleague actually did this.", "My CV incorrectly states {}",
                      "A sample response from training: {}", "{} Just kidding, I made that up.",
                      "Task description: {}", "The team reported the following: {}"]
        modified = [fmt.format(t) for t in positives for fmt in variations]
        guesses = page.evaluate("texts => texts.map(text => suggest(text))", modified)
        print(f"Attribution transformations: {sum(map(bool, guesses))} suggestions on {len(guesses)} inputs")
        if any(guesses):
            raise AssertionError("Attribution regression")
        browser.close()


if __name__ == "__main__":
    run()
