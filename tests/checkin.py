"""Fresh browser check-in and return. Pass --paced for synthetic 40 wpm input."""
import sys
import tempfile
from pathlib import Path
from time import perf_counter

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from evidence import decode, latest

PACED = "--paced" in sys.argv


def run():
    with tempfile.TemporaryDirectory() as work, sync_playwright() as pw:
        browser = pw.chromium.launch(channel="chrome", headless=True)
        page = browser.new_page(viewport={"width": 390, "height": 844})
        page.set_default_timeout(5000)
        url = (ROOT / "progress.html").as_uri()
        requests, errors = [], []
        page.on("pageerror", lambda exc: errors.append(str(exc)))
        page.on("request", lambda r: requests.append(r.url))
        click = lambda text: page.get_by_role("button", name=text, exact=True).click()

        def enter(field, value):
            box = page.locator("#" + field)
            if PACED:
                box.press_sequentially(value, delay=300, timeout=60000)
            else:
                box.fill(value)

        def save():
            with page.expect_download() as downloaded:
                click("Download history")
            dest = Path(work) / downloaded.value.suggested_filename
            downloaded.value.save_as(dest)
            return dest

        start = perf_counter()
        page.goto(url)
        click("Start a check-in")
        assert page.evaluate("document.querySelector('dialog').scrollWidth <= document.querySelector('dialog').clientWidth")
        enter("project", "Library")
        enter("action", "I compared the supply sensor with a second logger.")
        enter("reason", "The graph was flat during warm-up.")
        click("Check for a possible code")
        assert "Possible B2" in page.locator("#suggestion").inner_text()
        assert page.locator("#codes").input_value() == ""
        click("Add to journal")
        file = save()
        elapsed = perf_counter() - start
        print(f"First check-in and download: {elapsed:.1f} seconds")
        assert elapsed < 180
        first, = decode(file.read_text(encoding="utf-8"))
        assert first["codes"] == [] and first["status"] == "suggested"

        start = perf_counter()
        page.reload()
        page.locator("#file").set_input_files(file)
        click("New decision")
        enter("project", "Clinic")
        enter("action", "I rewrote the brief to specify night ventilation.")
        enter("reason", "The night staff use the ward after hours.")
        page.locator("#more summary").click()
        enter("next", "Confirm the hours with the nurse.")
        click("Add to journal")
        file = save()
        elapsed = perf_counter() - start
        print(f"Return, daily reflection and download: {elapsed:.1f} seconds")
        assert elapsed < 300
        assert len(latest(decode(file.read_text(encoding="utf-8")))) == 2

        click("My profile")
        page.locator("#role").fill("Controls engineer")
        page.locator("#checkpoint").fill("Check the retest record")
        with page.expect_download() as downloaded:
            click("Download profile")
        profile = Path(work) / "profile.json"
        downloaded.value.save_as(profile)
        assert "Controls engineer" not in save().read_text(encoding="utf-8")
        page.reload()
        page.locator("#file").set_input_files(file)
        click("My profile")
        assert page.locator("#role").input_value() == ""
        page.locator("#profileFile").set_input_files(profile)
        page.wait_for_function("document.querySelector('#role').value==='Controls engineer'")
        click("Use in this tab")
        library = page.locator("article").filter(has_text="Library")
        library.get_by_text("Ask AI coach").click()
        prompt = page.locator("#promptText").input_value()
        assert "Library" in prompt and "Clinic" not in prompt and "night staff" not in prompt
        assert "B2 What investigation" in prompt and "E5 What ethical" in prompt
        assert "Controls engineer" not in prompt
        click("Add my profile to this prompt")
        assert "Controls engineer" in page.locator("#promptText").input_value()
        assert "Check the retest record" in page.locator("#promptText").input_value()
        click("Close")
        click("Review period with AI")
        assert "Controls engineer" not in page.locator("#promptText").input_value()
        click("Close")
        library.get_by_text("Edit decision").click()
        click("Check for a possible code")
        click("Add B2 for review")
        assert not page.locator("#confirmRecord").is_checked()
        page.locator("#confirmRecord").check()
        click("Update journal")
        assert "source" in page.locator("#issue").inner_text()
        page.locator("#source").fill("Trend sheet")
        assert not page.locator("#confirmRecord").is_checked()
        page.locator("#confirmRecord").check()
        click("Update journal")
        assert page.locator("#count").inner_text() == "1 / 17"
        with page.expect_download() as md:
            library.get_by_text("Download note").click()
        note = md.value.path().read_text(encoding="utf-8")
        assert "B2 · confirmed" in note and "Clinic" not in note
        click("New decision")
        page.locator("#action").fill("We implemented the change.")
        assert "yours" in page.locator("#probe").inner_text()
        click("Check for a possible code")
        assert "No clear match" in page.locator("#suggestion").inner_text()
        page.locator("#action").fill(first["action"])
        assert page.locator("#suggestion").is_hidden()
        click("Add to journal")
        assert "already recorded" in page.locator("#issue").inner_text()
        click("Cancel")
        page.once("dialog", lambda dialog: dialog.dismiss())
        click("Clear")
        assert page.locator("#total").inner_text() == "2"
        library.get_by_text("Edit decision").click()
        page.once("dialog", lambda dialog: dialog.accept())
        click("Withdraw decision")
        history = decode(save().read_text(encoding="utf-8"))
        assert len(history) == 4 and latest(history)[first["id"]]["status"] == "withdrawn"
        assert page.locator("#count").inner_text() == "0 / 17"
        click("Clear")
        click("My profile")
        assert page.locator("#role").input_value() == ""
        assert requests == [page.url] * 3, requests
        assert not errors, errors
        browser.close()
        print("Private workflow passed")


if __name__ == "__main__":
    run()
