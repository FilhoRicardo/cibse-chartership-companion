# Your private Notion journey

Say **“Let's start my chartership journey.”** Follow the [connection steps](connect.md), choose a private home and review the [proposed layout](workspace.md). You can reuse an existing diary. The companion checks the page before recording personal details and asks separately about saving your profile. Keep the home link for returning sessions. The standalone offline browser never connects to Notion.

| Try asking | What to expect |
| --- | --- |
| What did I leave open yesterday? | Unresolved questions with links to the original notes |
| I found the test log. Update Tuesday's entry. | A dated update preserving the original and checking which question it resolves |
| Cross-check my B2 examples this month. | Personal investigations with their rationale, links and any missing evidence |

For example, after investigating sensor drift you might accept B2 but still need the comparison log. B2 then appears in **Confirmed** while **Follow-up** still says "Find comparison log". A weekly recap links to that same investigation.

## Optional task links

Use only a nominated Tasks source with permission. Read tasks edited or completed during the local period, including all pages of results. Deduplicate by page ID. If completion timestamps are unavailable, say so. Ask what the engineer actually did. Keep approved task links in the body or merge into the existing Tasks relation without dropping earlier links. Never change tasks as part of filing.

## Monthly evidence and offline review

For a simple handover, open your own evidence file in the offline journal and choose a week or month. **Download period review** produces Markdown with dated decision IDs, revisions, source status, counts and follow-ups. Review it before copying into an approved private page. Keep the same page for a period. Reconcile IDs and mark superseded claims explicitly, especially after withdrawals. An absent row alone is insufficient reason to remove an existing note. No connector is needed for this manual transfer.

If the engineer wants a separate private evidence database, use one row per decision revision with the [evidence fields](evidence.md). Use id as title, revision as number, date as a date without time, codes as multi-select, status as select and the remaining fields as text. Use an exact ID plus revision lookup before creating a row. Never overwrite an earlier correction. Search all pages for later revisions before filtering by month. If the connector cannot do this reliably, use the existing journal notes to prepare a private draft instead.

For an offline transfer, map a private CSV export to this exact header, retaining all revisions in order. Remove unrelated columns, use ISO dates and quote cells containing commas. The converter expects this mapped form. It does not interpret localised dates or infer properties.

```csv
id,revision,date,project,action,reason,outcome,source,codes,status,next
```

Pipe UTF-8 CSV into `python -X utf8 evidence.py from-csv` with private stdin. Save the JSON output outside Git. This step performs no database writes. Review every row, check source availability and open the full JSON in [the viewer](../progress.html). When merging into existing local evidence, compare revisions by ID and send only approved successive changes via the update command. Never import an external confirmation as your own without checking it.
