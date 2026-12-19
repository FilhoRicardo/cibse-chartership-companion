# CIBSE Chartership Companion

Turn everyday engineering decisions into a private diary of evidence for MCIBSE / CEng. The companion asks one question at a time, suggests competences and helps you prepare for professional review.

## Choose your assistant

[![Download ChatGPT ZIP](docs/download-chatgpt.svg)](https://github.com/FilhoRicardo/cibse-chartership-companion/releases/download/v0.3.1/cibse-chatgpt.zip) [![Download Claude ZIP](docs/download-claude.svg)](https://github.com/FilhoRicardo/cibse-chartership-companion/releases/download/v0.3.1/cibse-claude.zip) [![Download Codex CLI ZIP](docs/download-codex.svg)](https://github.com/FilhoRicardo/cibse-chartership-companion/releases/download/v0.3.1/cibse-codex.zip)

**ChatGPT web** and **Claude** users can upload the ZIP where their account allows it. **Codex CLI** users extract the ZIP first. [Follow the illustrated installation guide](docs/install.md) · [All v0.3.1 beta downloads](https://github.com/FilhoRicardo/cibse-chartership-companion/releases/tag/v0.3.1)

### Start a conversation

> Let's start my chartership journey.

Try a **fictional demo** with no account setup in Notion, or [connect Notion](docs/connect.md) to start your personal journey. Choose a private page, review the [proposed layout](docs/workspace.md) and tell the companion about one decision. Save the private page link to resume in another chat.

[Explore all eight skills](docs/plugin.md) · [Read a sample diary entry](examples/pump.md) · [Check the competence prompts](docs/competences.md)

**Public beta** · Independent of CIBSE and the Engineering Council. Verify suggestions against current guidance. Live Notion filing and Claude conversations still need real-world testing. Keep confidential project details out of chat and GitHub issues.

## Explore the fictional engineering story

![CIBSE Chartership Companion demo showing two classrooms with identical temperature readings](docs/companion.png)

[**Open the interactive story**](index.html) · [**Start your journal**](progress.html) · [Design and demo guide](docs/identity.md)

Try Maya’s investigation at Alder School. Compare two temperature sources, choose your questions and follow the evidence from January to June. The scripted story uses fictional records. Download and open `index.html` in your browser to try it offline. Keep `progress.html` beside it to open the working journal. If you have the full project folder, you can also open the Notion guide.

## Separate offline tools and attachment exercises

The remaining instructions cover the standalone project. Offline files and attachment exercises do not create or sync a plugin journey.

### Try your first check-in

**Download [progress.html](progress.html) and open it in a browser.** On GitHub, use the download button on the file page. This one file works offline without Git, Python, an account or a connection to an AI service.

1. Choose **Start a check-in**. Describe one thing you personally did. Give a reason if you know it. **Check for a possible code** offers a question based on English wording in your action. Accept a suggestion only if it fits. Leaving the codes blank is fine.
2. Select **Add to journal**. For a follow-up interview, choose **Ask AI coach** on the decision. Review the text and paste it into your approved chat. Only that decision goes into the prompt. Return to **Edit decision** to record any changes.
3. Use **Download history** and check the file saved to a private location. Nothing is stored automatically. Next time choose **Open evidence file** and pick the latest copy. Use **Download note** for a single Markdown entry.

Want to pick up a conversation later? **My profile** lets you save your role, focus, review preferences and a checkpoint in a separate private file. Next time choose **My profile → Open profile → Use in this tab**. Select **Add my profile to this prompt** only when you want those details included. **Clear** removes both the journal and the profile from the tab. It leaves downloaded files alone.

The offline check uses conservative rules. It can miss relevant work or misunderstand a sentence. [See the measured results and limitations](benchmark/README.md). AI coaching is optional and runs in your own chat.

## Prefer starting in chat?

Choose whichever route suits your agent.

- **Chat with attachments** — download [AGENTS.md](AGENTS.md) and [competences.md](docs/competences.md). Attach both to the same conversation.
- **Agent with folder access** — clone the repo or download and extract its ZIP. Open the project folder in your agent. Fork only if you want your own GitHub copy.

Use an approved service and anonymise your examples before sharing. Paste this prompt in either case.

```text
Read AGENTS.md and start a check-in with CIBSE Chartership Companion. Get to know my role through
one decision I made this week. Ask one question at a time. Show me
my profile and first note before saving anything.
```

![Two ways to start a conversation with CIBSE Chartership Companion, review suggested evidence, keep a private note and return daily or weekly](docs/start.svg)

## Start with your own documents

Already have a CV or a project list? Share an approved, anonymised excerpt and say **“Grill me with my docs.”** The agent checks what the document establishes, probes your personal judgement and keeps a working record as you clarify it. Say “pause” for a checkpoint. You can also start from memory.

With the folder open, try either shortcut. The skill needs the rest of the repository.

| Agent | First conversation | Deeper interview |
| --- | --- | --- |
| Codex | `$cibse-journal` | `$cibse-journal Grill me with my docs` |
| Claude Code | `/cibse-journal` | `/cibse-journal Grill me with my docs` |

You can keep a short **private profile** with your role, registration goal, preferred rhythm and agreed terminology. You decide separately whether to save it. Each **journal entry** captures a decision, your reasoning, evidence and what remains open. [Follow an interview from a CV claim to a corrected record](examples/interview.md).

## What a quick check-in sounds like

> **You** · We nearly ordered a bigger pump. I asked for a second pressure reading first.
>
> **Agent** · What made you doubt the first reading?
>
> **You** · It barely changed with speed. I compared the transmitter with a calibrated gauge. The gauge responded normally. I recommended checking the transmitter before we spent anything.
>
> **Agent** · That's a possible **B2** example. You chose a way to test a specific doubt. Did anyone act on your recommendation? We can leave the outcome open.

[See the finished entry](examples/pump.md) · [Explore all 17 competences](docs/competences.md) · [Connect Notion](docs/notion.md)

Review the draft and correct anything you didn't personally do. Copy the approved note into your private journal or choose a storage option below. Keep real notes outside the repo. For a fresh chat, provide the instructions again and bring your previous note if the agent can't access it.

## What to say next

| Say this | What you get |
| --- | --- |
| “Resume my interview” | The next unresolved question from a shared checkpoint |
| “Update my profile” | Review changes to your role, goals or preferences before keeping them |
| “Open my day” | Unfinished items and an offer to make tasks |
| “Close my day” | A journal entry from your account and approved tasks |
| “Review my week” | A synthesis of daily entries, or a fresh interview if you skipped them |
| “Review my month” | Confirmed and suggested decisions, a gap to explore and an interview question |
| “Show my evidence map” | A private file for the offline viewer after you review the records |
| “What am I missing?” | Examples by competence, uncertain claims and one development opportunity |
| “Help me defend that decision” | A follow-up about your judgement, alternatives or evidence |

Choose daily, weekly or a mix. A day without competence evidence is still worth recording.

## Review a day, week or month

Pick a **Period** to see your latest records for those decision dates. Weeks start on Monday. **Download period review** gives you a Markdown summary for your own notes or a private Notion page. **Review period with AI** prepares an editable prompt with counts for the full selection and recent examples. Redact it before sharing. Neither export includes older revisions or withdrawn decisions.

Choose **Try fictional data** in [progress.html](progress.html). Pick a competence to see the engineering decisions behind it. Select **Clear** to leave the demo. You can [bring your own evidence](docs/evidence.md) from chat, Markdown or [Notion](docs/notion.md). Suggested mappings stay separate from the ones you confirm.

## Where notes live

- **Chat only** works immediately. Nothing is written by the repo.
- **Local Markdown** uses [a Python helper](docs/local.md) with no dependencies beyond Python 3.10+. It keeps notes in `~/.cibse-journal` by default.
- **Notion** uses your agent's authorised connector and your own private Notes database. [Set up the journal and task links](docs/notion.md).

The agent conducts the interview and suggests mappings. The optional helper stores and retrieves text. No API key or scheduled service is bundled. [Adapt the end-of-day routine](docs/routine.md) for private backups and housekeeping.

## Scope

Independent project for Member with Chartered Engineer registration. Verify your evidence, authorship, confidentiality and current AI-use requirements before relying on a note. Check [CIBSE Member guidance](https://go.cibse.org/mcibse-app-guidance-20261) and [UK-SPEC](https://www.engc.org.uk/media/3405/uk-spec-fourth-edition.pdf). No affiliation with CIBSE or the Engineering Council.

[Contribute a fictional scenario](CONTRIBUTING.md) · [MIT licence](LICENSE)

The interview approach draws inspiration from [Matt Pocock's Grill with Docs](https://github.com/mattpocock/skills/tree/main/skills/engineering/grill-with-docs). The engineering prompts and private records here work independently of his skills.
