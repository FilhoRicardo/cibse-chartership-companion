# Development roadmap and evidence log

The target is a private journal an engineer can use without Git and without an account with this project. Keep the application repository and real records out of development.

## Release checks

- [x] Check all 17 prompts against Member guidance, build 100+ fictional scenarios and a reproducible scoring harness.
- [x] Evaluate actual mapping suggestions and review false positives, missed evidence and ambiguity. Aim for ≥95% precision with substantial recall and zero unsupported credits. Publish conditions and limitations with results.
- [x] Exercise the first note in under three minutes and a returning reflection in under five. Document what was timed and what remains untested.
- [x] Keep local context bounded and preserve corrections across daily, weekly and monthly reviews. Verify profile consent, evidence ownership, source status and duplicate handling.
- [x] Provide visual progress with traceable gaps, development opportunities and interview follow-ups. Distinguish user confirmation from suggested evidence.
- [x] Support Notion and chat-only users with tested transfer paths. Do not require a live workspace to try the product.
- [x] Test a fresh checkout, review privacy and accessibility, run regressions and report residual risks. Keep commits local.

## 18 December 2026 · Local release verification

Tested commit 4354f5f in a fresh local Git clone with Python 3.14 on Windows and desktop Chrome. All 37 standard-library tests passed with site packages disabled. Both host skill manifests passed validation. A disposable private home exercised daily and weekly saves, profile recall and the combined monthly brief. The browser test covered mapped Notion CSV through JSON, corrected revisions in a week across New Year, a scoped chat prompt, Markdown review download, partial-record warnings and inert imported markup. The standalone HTML also worked outside the checkout at 320 CSS pixels with keyboard entry, Escape and labelled fields. The initial browser harness redirected the Chrome home and failed to launch. The successful run used Playwright's temporary browser profile and isolated the journal CLI home separately.

The paced browser retest took 29.1 s for a first note and 40.5 s for a returning note, including downloads. The browser uses a separate optional profile and requires an explicit action to include it in each prompt. The CLI brief groups revised decisions with optional notes and preferences in one call. A Windows newline retry bug was fixed. Evidence updates preserve revisions and require explicit confirmation for credit. The latest browser mapping run repeated 80 correct suggestions, 5 misses and 0 false positives on the main set. Additional tests and limitations are in the [benchmark record](benchmark/README.md).

Privacy review covered the tracked file list, ignore examples, local-only browser requests, linked storage paths, profile separation and a targeted scan of 86 historical file versions through 4354f5f. The only match was the intended licence credit. The scan is not a guarantee against disclosure. Files remain unencrypted, including old revisions. Protect downloads, backups and any text shared with an external agent.

### Further validation

Run a blinded external-model evaluation on unseen cases and observe real engineers using their preferred devices before making population-level time or accuracy claims. Live Notion page creation, external chat behaviour, hosted CI and a full accessibility audit were outside the local tests. The Notion connector workflow requires the user's own authorised workspace. No remote publication was attempted.

## 18 December 2026 · Offline mapping checks

Added opt-in wording checks that present one interview question and require a separate click to add a code. Read the [measured results](benchmark/README.md) before interpreting the numbers. Early testing found frequent suggestions on quoted or retracted work and on administrative tasks. Required a direct account, domain context and no clear ownership conflict. Retested 177 distinct cases and 1,020 attribution variants. The separate in-session AI comparison was unblinded. Independent model performance remains unknown.

## 18 December 2026 · Single-file onboarding

The offline page can now start a journal, edit a decision, retain revisions, withdraw a claim, prepare a focused chat prompt and export both individual notes and the complete private file. The code prompts are checked against the maintained sheet. A local Chrome run of `python tests/checkin.py --paced` at 390 × 844 CSS pixels used fictional text at 300 ms per character. It took 29.3 s to open the file, enter an alias, action and rationale, and download the first journal. A reload, file import, second entry with a follow-up and download took 40.8 s. The first attempt hit a harness timeout of five seconds for typing a sentence. Only the typing action timeout was raised. Both checks retain the 180 s / 300 s limits. These are prepared examples. Human reading, thinking, finding the project, a real phone keyboard and optional chat latency were not tested.

The browser regression exercise also checks isolation of the selected prompt, duplicate prevention, explicit reconfirmation, invalid confirmation, unsaved changes and withdrawn revisions. Screen review covered desktop and mobile-width Chrome. Keep the full history private. Changes are held in memory until downloaded.

## 18 December 2026 · Baseline and mapping review

At c8f1775 the 14 tests passed. Agent guide and prompts totalled 2,020 words. The initial local read benchmark on Windows with Python 3.14 and 365 synthetic daily files yielded medians of 11.50, 11.09, 20.62 and 292.11 ms for one, seven, thirty and 365 days. A thirty-day raw review returned 3,720 words. Compare on the same machine and allow for filesystem variation.

Checked the CIBSE Member PDF pages 1–7 and clarified B3 for existing systems, E1 for regulatory duties and E3 for economic impacts. Updated prompts now take 502 words. Added 85 positive and 35 insufficient-evidence vignettes and scorer tests. The lexical control scored 22 correct suggestions, 31 false positives, 63 misses and 12 unsupported suggestions (41.51% precision, 25.88% recall, 37.5% exact accuracy). Do not use the lexical control for live credit. This is a comparator, not an AI accuracy measurement. [Evaluation procedure](benchmark/README.md).

Review found that the previous range reader enumerates all Markdown files even for yesterday, returns whole overlapping weeks and has no compact handover. Prioritise a bounded read and explicit period handling.

## 18 December 2026 · Evidence review

Added a private versioned evidence file, explicit confirmation gate, monthly summaries, offline competence map and a mapped CSV transfer for Notion. Browser verification used fictional records only. Checked all 17 interview prompts, gap opportunities, desktop and narrow width, monthly filtering, later corrections and withdrawal, malformed history, inert markup, a CSV round trip and absence of external requests. The initial browser test compared UNC hostname case literally. It now checks the single canonical file URL actually loaded. Unit tests cover retries, consent flag, failed replacement, conflicts, revision order and CLI reads. Confirmations remain user judgements. Existing Markdown is never silently converted. Live connector permissions and actual model accuracy remain unverified.

## 18 December 2026 · Short reads and handover

The short reader now probes only dated files for periods up to 32 days. A repeat of the synthetic benchmark measured 0.99, 3.78, 16.11 and 420.79 ms respectively. The 30-day open-item digest used 90 words versus 3,720 for a full review. Its savings depend on note content and it must not replace a full evidence review. A full-year timing increase prompted a separate alternating comparison of the old and new implementations over the same files (eight runs each, medians 73.73 vs 72.87 ms). Treat timings as environment dependent. 21 tests passed. Open-item extraction still relies on heading conventions and requires reconciliation by the agent.
