# Use a private Notion workspace

This is a recipe for an agent with a Notion connector. No integration token belongs in the repo. For a first run ask the agent to inspect only the Notes and Tasks sources you nominate and propose a mapping before changing anything. Check page sharing and inherited access first.

## Optional private profile

With explicit consent, agree on one private page named **CIBSE Journal – Profile** outside the dated Notes view. Check its parent and sharing before writing. Reuse an existing page by its approved ID. If ambiguous, ask which to use. Append only approved dated changes and verify by reading back. Apply the latest explicit correction per field. Never copy a CV or raw project documents into the profile. If the page is unavailable, return a copyable profile in chat.

## Reuse your Notes database

One entry represents one local day or one Monday-based week. Map existing fields by meaning. Create missing properties only with permission.

| Property | Type | Use |
| --- | --- | --- |
| Name | Title | CIBSE Journal – 2026-03-10 or CIBSE Journal – week of 2026-03-09 |
| Type | Select | Journal |
| Date | Date | Day or Monday of the week |
| Period | Select, optional | Daily or Weekly |
| Tasks | Relation, optional | Approved links to the existing Tasks database |

Without a relation, place approved task links in the body. Without Date or Period, use the exact title as the key. Keep database identifiers and field mappings in private preferences outside the clone. A filtered Notes view showing Journal entries sorted by Date descending is enough to get started.

## Try this in chat

> Use my private Notes database for this journal. Show me how its fields map first. Review this week's completed or edited Tasks with me. Don't change tasks. Show me the note before saving.

1. Resolve the intended database unambiguously. If access is missing, provide Markdown. Never broaden permissions or make a page public.
2. Use the user's local start inclusive and next-day boundary exclusive. Collect all pages of results. Combine tasks edited in the window with tasks completed in the window using a completion timestamp where available. Deduplicate by page ID. If completion history is unavailable, state the limitation. Confirm actual contribution with the user.
3. Look up Type Journal and the exact title. Also check Date and Period if available to catch renamed entries. Resolve multiple matches with the user. Read existing blocks and relations before proposing additions.
4. After approval, recheck for an existing entry. Create only if absent. Otherwise append new facts under a dated update with the relevant headings. Preserve user text and existing relations. If you cannot safely merge relations, add inline links instead.
5. Read the page back, verify the new content and return its private link. After any failed write, re-read before retrying. Never claim success on an uncertain response.

For weekly reviews link the original daily pages. Carry forward only unresolved items. A weekly-only user can start with one conversation and no Tasks database.
