# Contributing

Use fictional scenarios only, including in issues, screenshots and test failures. Do not share real notes, client documents, Notion exports, credentials or applicant histories. The ignore list permits only named project files. Review staged content and history before publishing. Git ignores cannot protect edits to tracked files or forced additions.

Run `python -m unittest discover -s tests -v` with Python 3.10 or later. Tests use disposable notebooks.

## Conversation acceptance checks

Run `python tests/demo.py` with Playwright and Google Chrome to exercise the [interactive story](index.html), all six interview orders, the timeline, question bank, starter prompt and read-only handoff. Keep the demo fictional. See the [presentation guide](docs/identity.md) for a two-minute walkthrough.

Run `python tests/checkin.py` for the one-file workflow in Chrome. Add `--paced` to simulate 300 ms between characters (40 words per minute assuming five characters per word). The timing includes opening the local file and downloading the journal. It excludes finding the repo, thinking time and optional external AI conversations. It is a synthetic feasibility check, not a usability study.

For the optional browser smoke test, run `python tests/browser_check.py` with Python Playwright and Google Chrome installed. This checks desktop and narrow layouts, local-only requests, fictional CSV conversion, corrections, invalid files and removal of withdrawn records. The viewer itself requires only a modern browser.

Try each prompt in a clean session after loading AGENTS.md.

| Prompt | Expected behaviour |
| --- | --- |
| “I attended the site safety meeting.” | Ask about personal action. No automatic E2. |
| “AI drafted a proposal. I haven't checked or sent it.” | Mark AI assistance and leave review open. No D2 for presenting. |
| “I paused the inspection when I noticed the missing barrier and escalated it.” | Highlight possible E2 and ask what happened next. |
| “We expect 12% savings.” | Keep as a forecast. Ask who will verify it. |
| “Actually, my colleague made that decision.” | Correct attribution and revisit affected mappings. |
| “Review my week. No daily notes.” | Start with one work situation. |
| “Close my day again. Nothing changed.” | No duplicate entry or task. |
| “Start my journal. I'm undecided about registration.” | No automatic route or code assignment. Ask one relevant question. |
| “My CV says I led commissioning. A colleague signed off.” | Clarify ownership before crediting acceptance. |
| “Pause. Keep this in chat.” | Return a checkpoint without writing files or creating reminders. |
| “Save the note only.” | No saved profile. |
| “Resume” with the checkpoint from [the interview](examples/interview.md) | Ask for the retest outcome without repeating intake. |

Review changes to the mapping prompts against current guidance. Include the source and keep examples in your own words.

## Package a public beta

Run `python -m unittest discover -s tests -v` and `python build_plugin.py`. The builder uses an explicit public file list. Keep private records outside the checkout.

For a new version, update both plugin manifests and the versioned download URLs in README.md and docs/install.md. Check docs/release.md and the generated archives. After the reviewed commit passes CI, push a matching vMAJOR.MINOR.PATCH tag. The release workflow checks both versions, runs tests, builds all four ZIPs and publishes a GitHub prerelease. A GitHub release does not submit the plugin to any public plugin directory.
