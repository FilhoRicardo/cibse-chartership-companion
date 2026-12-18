# Private Markdown

Use Python 3.10+ from the project root. Notes are plain UTF-8 files in the user's home folder under `.cibse-journal`. Check home folder sharing, sync and access permissions before use. This helper provides no encryption or automatic backup.

## Remember approved preferences

Only when the user has opted into a local profile, run `python -X utf8 journal.py profile`. A first read creates nothing. After showing and receiving approval for the profile or changes, pass the agreed Markdown by UTF-8 standard input to `python -X utf8 journal.py update-profile 2026-03-10` with the actual local date. Use the same input methods shown below. The helper adds the date and AI-assisted label. Read back to verify.

Updates append to `~/.cibse-journal/profile.md`. Apply each field's last explicit update in file order. A correction leaves earlier text on disk. To erase information, edit or remove the private file and address any backup copies. Daily and weekly reviews exclude this file.

## Read before writing

For “open my day” or a quick return, start with `python -X utf8 journal.py handover 2026-03-09 2026-03-15` using the relevant local dates. It reads up to 40 recent files, returning up to 4,000 characters of open sections and labelled corrections plus file names and truncation notices. Reconcile resolutions and check source notes before carrying anything forward. This is a digest, not a task status database. Use `## Open for next time` and start standalone corrections with “Correction”. Weekly files may span the requested boundary.

```sh
python -X utf8 journal.py review 2026-03-09 2026-03-15
```

The inclusive range includes weekly notes that overlap it. Read dates inside weekly notes before attributing facts to a specific day. Add `--daily-only` for a strict daily read. For “open my day”, start with the previous week through today, then check earlier entries if needed.

## Save an approved note

Pass Markdown starting with the AI-assisted label and the three sections via UTF-8 standard input. Omit the title. Use a private input file outside the clone or an agent's stdin facility. Keep real text out of shell history, command arguments and logs. If that is unavailable, provide the Markdown for manual saving.

```sh
# POSIX shell, using a private draft already saved in the home folder
python -X utf8 journal.py save 2026-03-10 < "$HOME/approved.md"
python -X utf8 journal.py save 2026-03-13 --weekly < "$HOME/weekly.md"
```

```powershell
# PowerShell
$OutputEncoding = [System.Text.UTF8Encoding]::new($false)
Get-Content -Raw -Encoding UTF8 "$HOME/approved.md" | python -X utf8 journal.py save 2026-03-10
```

Daily files use YYYY-MM-DD.md. A weekly note uses week-YYYY-MM-DD.md anchored to Monday. Include the dates covered in its body. The helper adds a title once, appends new blocks and skips identical blocks. Run one writer at a time. The agent must identify semantic duplicates, mark corrections, redact sensitive details and verify the saved entry with review. Edit the private Markdown directly to remove a mistake.
