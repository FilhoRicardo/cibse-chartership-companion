"""Optional local smoke test. Requires Playwright and installed Chrome."""
import csv
import io
import json
import subprocess
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright


def run():
    with sync_playwright() as automation:
        browser = automation.chromium.launch(channel="chrome", headless=True)
        page = browser.new_page(viewport={"width": 1200, "height": 900})
        errors, requests = [], []
        page.on("pageerror", lambda exc: errors.append(str(exc)))
        page.on("request", lambda r: requests.append(r.url))
        url = (Path(__file__).resolve().parents[1] / "progress.html").as_uri()
        page.goto(url)
        page.locator("#sample").click()
        assert page.locator(".tile").count() == 17
        assert page.locator("#count").inner_text() == "3 / 17"
        page.locator("#period").select_option("2026-03")
        assert page.locator("#total").inner_text() == "3"
        for tile in page.locator(".tile").all():
            tile.click()
            assert page.locator("#details .question").inner_text().endswith("?")
            if not page.locator("article").count():
                details = page.locator("#details").inner_text()
                assert "Possible next step" in details and "undefined" not in details
        page.locator('[aria-label^="B2 "]').click()
        assert page.locator("article").count() == 1
        assert "Trend sheet" in page.locator("#details").inner_text()
        if len(sys.argv) > 1:
            page.screenshot(path=sys.argv[1], full_page=True)
        page.set_viewport_size({"width": 340, "height": 760})
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
        def upload(rows):
            page.locator("#file").set_input_files(dict(name="evidence.json",
                mimeType="application/json", buffer=json.dumps(rows).encode()))
        first = page.evaluate("example[0]")
        csv_text = io.StringIO()
        writer = csv.DictWriter(csv_text, fieldnames=list(first))
        writer.writeheader()
        writer.writerow(dict(first, codes="B2", project="Café, East"))
        writer.writerow(dict(first, codes="B2, D2", project="Café, East", revision=2, status="suggested"))
        converted = subprocess.run([sys.executable, "-X", "utf8", "evidence.py", "from-csv"],
            input=csv_text.getvalue().encode("utf-8-sig"), capture_output=True,
            cwd=Path(__file__).resolve().parents[1], check=True)
        upload(json.loads(converted.stdout))
        page.wait_for_selector("#details article:has-text('Café, East')")
        assert page.locator("article").count() == 1
        assert page.locator("#pending").inner_text() == "1"
        assert page.locator("#count").inner_text() == "0 / 17"
        second = dict(first, revision=2, codes=["A1"], action="<img src=x onerror=alert()>")
        upload([first, second])
        page.wait_for_selector("#details article:has-text('onerror')")
        assert not page.locator("img").count()
        assert page.locator('[aria-label^="B2 "]').get_attribute("aria-label").endswith("0 confirmed, 0 suggested")
        upload([first, dict(first, revision=2, codes=[], status="withdrawn")])
        page.wait_for_function("document.querySelector('#total').textContent === '0'")
        upload([second])
        page.wait_for_selector("#status.error")
        # A Monday-based week can span two months and calendar years.
        feb = dict(first, id="outside", date="2026-02-01", project="Outside scope")
        dec = dict(first, id="dec", date="2025-12-31", action="Old version", project="Year end")
        fix = dict(dec, revision=2, action="I checked the meter readings.", codes=["B1"])
        jan = dict(first, id="jan", date="2026-01-02", project="January")
        dropped = dict(jan, id="removed", project="Retracted")
        upload([dec, jan, feb, fix, dropped, dict(dropped, revision=2, codes=[], status="withdrawn")])
        page.wait_for_selector("article:has-text('Year end')")
        page.locator("#period").select_option("w:2025-12-29")
        assert page.locator("#total").inner_text() == "2"
        page.locator("#reviewChat").click()
        text = page.locator("#promptText").input_value()
        assert "Year end" in text and "January" in text
        assert all(s not in text for s in ("Outside scope", "Retracted", "Old version"))
        page.locator("#closeChat").click()
        with page.expect_download() as downloaded:
            page.locator("#reviewNote").click()
        md = downloaded.value.path().read_text(encoding="utf-8")
        assert "Year end" in md and "January" in md and "Outside scope" not in md
        assert "| B1 | 1 | 0 |" in md and "Old version" not in md
        for key in ["2025-12", "2025-12-31"]:
            page.locator("#period").select_option(key)
            assert page.locator("#total").inner_text() == "1"
            assert "I checked the meter readings." in page.locator("#details").inner_text()
        upload([dict(first, id=f"d-{i}", reason="R"*750) for i in range(50)])
        page.wait_for_function("document.querySelector('#total').textContent === '50'")
        page.locator("#reviewChat").click()
        text = page.locator("#promptText").input_value()
        assert "Partial detail" in text and "of 50" in text and len(text) < 10000
        page.locator("#closeChat").click()
        page.locator("#clear").click()
        assert not errors, errors
        assert page.url.startswith("file:") and requests == [page.url], requests
        browser.close()
        print("Browser check passed")


if __name__ == "__main__":
    run()
