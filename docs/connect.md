# Connect Notion

Use the host's available Notion connection first. Offer only the relevant instruction, then wait. Some organisations restrict connectors. Respect those controls and the engineer’s confidentiality obligations. Sign in through the host or Notion browser flow. Never paste passwords, tokens or access codes into chat.

- **Claude or Codex with a connector interface** — find Notion in the host's connectors or plugins, choose Connect, select the intended workspace and review the access requested before accepting. If no option is available, check with the workspace administrator. Reopen the conversation if tools do not refresh.
- **Claude Code CLI** — check `/mcp` first. If absent, run `claude mcp add --transport http notion https://mcp.notion.com/mcp` in the terminal for the intended project. In Claude Code run `/mcp`, select Notion and complete browser sign-in.
- **Codex CLI** — check `codex mcp list`. If absent, run `codex mcp add notion --url https://mcp.notion.com/mcp`. If still signed out, run `codex mcp login notion` or use the existing server name. Complete browser sign-in and start a fresh session if necessary.

See the [official Notion connection instructions](https://developers.notion.com/guides/mcp/get-started-with-mcp) if the interface differs. The connector may have broader permissions than the selected page. Limit the companion's actions to the approved journey.

**Check access** by reading the supplied private page and matching its title with the user. If it is missing, verify the workspace, page link and authorised access. Never suggest publishing the page. A successful read does not prove write access. For an existing read-only diary, allow authorised reviews and report the limitation before attempting a save. If blocked, offer the fictional demo or a precise step to resume.
