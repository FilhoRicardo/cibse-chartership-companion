# CIBSE Journal

Turn a five-minute conversation about your engineering work into a dated record of decisions, outcomes and possible evidence for MCIBSE / CEng.

> **You** · We nearly ordered a bigger pump. I asked for a second pressure reading first.
>
> **Agent** · What made you doubt the first reading?
>
> **You** · It barely changed with speed. I compared the transmitter with a calibrated gauge. The gauge responded normally. I recommended checking the transmitter before we spent anything.
>
> **Agent** · That's a possible **B2** example. You chose a way to test a specific doubt. Did anyone act on your recommendation? We can leave the outcome open.

[See the finished entry](examples/pump.md) · [Explore all 17 competences](docs/competences.md) · [Connect Notion](docs/notion.md)

## Start a conversation

Fork or clone this repo and open the folder in an agent that can read files. Paste this into the chat.

```text
Read AGENTS.md and run my first CIBSE Journal check-in. Ask me one
question at a time. Start with what I did this week. Show me the note
before saving anything. Keep client and project names anonymous.
```

For chat without file access, attach [AGENTS.md](AGENTS.md) and [competences.md](docs/competences.md). Copy the finished note into your private journal. Bring the previous note to the next chat if your agent has no memory.

**A public fork is visible to others.** Keep real notes outside the clone. Use an AI service approved for the material you share. Remove identifying details before chatting.

## What to say next

| Say this | What you get |
| --- | --- |
| “Open my day” | Unfinished items and an offer to make tasks |
| “Close my day” | A journal entry from your account and approved tasks |
| “Review my week” | A synthesis of daily entries, or a fresh interview if you skipped them |
| “What am I missing?” | Examples by competence, uncertain claims and one development opportunity |
| “Help me defend that decision” | A follow-up about your judgement, alternatives or evidence |

Choose daily, weekly or a mix. A day without competence evidence is still worth recording.

## Where notes live

- **Chat only** works immediately. Nothing is written by the repo.
- **Local Markdown** uses [a Python helper](docs/local.md) with no dependencies beyond Python 3.10+. It keeps notes in `~/.cibse-journal` by default.
- **Notion** uses your agent's authorised connector and your own private Notes database. [Set up the journal and task links](docs/notion.md).

The agent conducts the interview and suggests mappings. The optional helper stores and retrieves text. No API key or scheduled service is bundled. [Adapt the end-of-day routine](docs/routine.md) for private backups and housekeeping.

## Scope

Independent project for Member with Chartered Engineer registration. Verify your evidence, authorship, confidentiality and current AI-use requirements before relying on a note. Check [CIBSE Member guidance](https://go.cibse.org/mcibse-app-guidance-20261) and [UK-SPEC](https://www.engc.org.uk/media/3405/uk-spec-fourth-edition.pdf). No affiliation with CIBSE or the Engineering Council.

[Contribute a fictional scenario](CONTRIBUTING.md) · [MIT licence](LICENSE)
