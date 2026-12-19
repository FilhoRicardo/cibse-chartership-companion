"""Verify the offline story, practice interviews and handoff to the real journal."""
import itertools
from pathlib import Path

from playwright.sync_api import sync_playwright


def run():
    root = Path(__file__).resolve().parents[1]
    with sync_playwright() as pw:
        browser = pw.chromium.launch(channel="chrome", headless=True)
        p = browser.new_page(reduced_motion="reduce")
        p.set_default_timeout(4000)
        errors, requests = [], []
        p.on("pageerror", lambda e: errors.append(str(e)))
        p.on("request", lambda r: requests.append(r.url))
        p.goto((root / "index.html").as_uri())
        for width in [320, 375, 640, 781, 960, 1024, 1440]:
            p.set_viewport_size({"width":width,"height":850})
            assert p.evaluate("document.documentElement.scrollWidth <= innerWidth"), width
            assert p.evaluate("document.querySelector('#model').getBoundingClientRect().bottom < document.querySelector('figcaption').getBoundingClientRect().top"), width
        p.locator("#logs").click()
        assert p.locator("#temp0").text_content() == "20.2°C"
        assert "4.6" in p.locator("#compare").inner_text()
        p.locator("#bms").click()
        assert p.locator("#temp1").text_content() == "21.4°C"
        for order in itertools.permutations([1, 2, 3]):
            p.locator("#reset").click()
            used = set()
            for number in order:
                p.locator("#options button").filter(has_text=f"0{number}").click()
                used.add(number)
                assert ("B2" in p.locator("#badge").inner_text()) == ({1, 2} <= used)
            assert "My colleague ran the retest" in p.locator("#entry").inner_text()
        p.locator("#next").click()
        assert "B3" in p.locator("#code").inner_text()
        expected = []
        for i, button in enumerate(p.locator("#months button").all()):
            button.click()
            expected.append(p.locator("#code").inner_text()[:2])
            assert p.locator("#map .have").count() == i
            assert p.locator("#map .now").count() == 1
            p.locator("#practice").click()
            for choice in p.locator(".choice").all():
                choice.click()
                assert p.locator("#feedback").inner_text()
            p.keyboard.press("Escape")
            assert not p.locator("#quiz").is_visible()
        for tile in p.locator("#map button").all():
            tile.click()
            assert p.locator("#prompt").inner_text().startswith(tile.inner_text())
        p.locator("#starter").click()
        assert "E5 What ethical" in p.locator("#text").input_value()
        p.locator("#showcase").click()
        assert p.locator("#total").inner_text() == "6"
        assert p.locator("#count").inner_text() == "0 / 17"
        assert p.locator("#download").is_hidden()
        assert p.locator("#new").is_hidden()
        assert p.evaluate("maya.map(r=>r.codes[0])") == expected
        p.locator("#clear").click()
        assert p.locator("#total").inner_text() == "0"
        p.locator("#start").click()
        assert p.locator("#action").input_value() == ""
        assert not errors, errors
        assert all(r.startswith("file:") for r in requests), requests
        browser.close()
        print("Offline CIBSE Chartership Companion demo passed")


if __name__ == "__main__":
    run()
