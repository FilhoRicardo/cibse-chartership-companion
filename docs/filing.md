# Notion diary

Use the [shared journey guide](journey.md) and the [workspace layout](workspace.md) for the approved private home. Limit reads to approved locations. Keep identifiers, profiles, tasks, raw files and unrelated chat out of the diary.

## Set up once

Inspect the nominated parent or database and resolve its actual data source. Check for an existing diary there before creating **CIBSE Diary**. Reuse matching properties by meaning. Show any schema changes before applying them. Never rename or replace existing fields. If properties or views cannot be created, keep the details in the page body and report which features remain manual.

| Field | Notion type | Purpose |
| --- | --- | --- |
| Name | Title | CIBSE Journal – 2026-03-10 or CIBSE Journal – week of 2026-03-09 |
| Date | Date | Local day or Monday starting the week, without time |
| Period | Select | Daily or Weekly |
| Suggested | Multi-select | Proposed codes awaiting the engineer's review |
| Confirmed | Multi-select | Codes explicitly accepted by the engineer |
| Follow-up | Text | Short outstanding question or blank when resolved |

For an undecided route, leave both fields empty with no predefined options in a new diary. Preserve any existing options. Use the [17 prompt codes](competences.md) for both multi-selects only for MCIBSE / CEng. In shared Notes use Type = Journal where available and scope every view and query to journal entries. Without Type restrict to the exact journal naming pattern or an agreed equivalent. If mixed records cannot be separated reliably, avoid creating views there.

Fetch the resulting schema before adding views. Reuse equivalent views. Where supported create these table views, newest Date first.

- **Diary** shows Date, Name, Period and Follow-up.
- **Open for next time** filters to non-empty Follow-up.
- **Competence check** shows Name, Date, Suggested and Confirmed side by side. Filter either code column to trace a competence. Include untagged entries so missed opportunities remain visible.

Verify filters and fields. A filter does not restrict access.

## File or update

1. Confirm the local date, period, redacted draft and intended destination. Query all result pages for the exact journal title and separately for Date plus Period to catch renamed entries. Keep Monday's daily and weekly entries separate. In mixed Notes without a reliable journal marker or Date and Period, ask for a known page link or confirmation this is a new entry before creating. If the lookup is incomplete, ambiguous or conflicts, stop before creating and resolve the match. Fetch existing text and properties before editing.
2. Keep the three journal sections. In the competence table include a decision reference (alias, date and action), rationale, mapping state and evidence pointer with its own status. A confirmed mapping can still have an unverified source. When criteria are undecided use “Mapping deferred pending route selection” with empty tags. For known criteria, no defensible mapping means empty tags and “No evidenced mapping this period.” Keep later outcomes tied to the original decision.
3. Recheck before writing. Create one page only when absent. On an existing page append only new facts or a dated correction naming the superseded claim. Never replace the body. Preserve manual edits, other properties and relations. If another edit intervenes, re-read and reconcile. Identical input means no write.
4. Derive the two code fields from active decision rows. A code can appear in both when different decisions have different states. Move a mapping only on explicit confirmation. Remove a superseded tag only when no other active row needs it and its origin is clear. Preserve unexplained manual tags and flag conflicts. Reconcile Follow-up with unresolved items, clearing only resolved items. On a partial write repair missing properties without repeating the body.
5. Read back the page and compare text, tags and follow-up. Return its private link and any discrepancies. After an uncertain response inspect state before retrying. If verification or a safe merge is impossible, describe what is uncertain and return the unsaved changes as Markdown.

## Read for a review

Use all pages of daily and overlapping weekly entries for the requested period. Filter decisions by their own local dates. Include later corrections and resolutions within authorised scope. Inspect page bodies, including untagged entries. Tags are an index, never proof. Link each decision to its original page. If a query, pagination or block read is incomplete, label coverage partial and avoid exhaustive claims. Reviewing does not authorise writing.
