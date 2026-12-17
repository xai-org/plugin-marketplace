---
name: report-on-thrivedesk-helpdesk
description: Pull ThriveDesk helpdesk reports. Get conversation and resolution counts per agent, and agent and team summaries, over a date range.
---

# Report on a ThriveDesk helpdesk

Use this skill when the person asks how the support team is doing. The ThriveDesk MCP server must be connected. See the `connect-thrivedesk-mcp` skill. The connection needs the Reports permission.

## What you can get

- Conversation and resolution counts for each agent.
- Summaries for agents and for teams.

Each report covers a date range that you set.

## Workflow

1. Get the date range from the person. If they say "last month", turn it into exact start and end dates and state them in the answer.
2. Pull the report for that range.
3. Give the numbers first. Then add a short note on what stands out, such as one agent with many more resolutions than the others.
4. Name the range and the workspace in the answer.

## Rules

- Report only what the tool returns. Do not estimate missing days.
- A connection covers one workspace. For a second workspace, the person needs a second connection.
- Reports are read-only. They change nothing.
- If the Reports permission is off, say so. The person can revoke the connection under Apps and connect again with the permission on.
