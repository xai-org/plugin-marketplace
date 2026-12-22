# Tellfix plugin for Grok Build

Connect Grok Build to [Tellfix](https://tellfix.app) to read and fix bug reports
from your users. Users report bugs and feature requests from the Tellfix widget
in your app, with the page, browser, console errors, and a screenshot attached.
Grok Build reads them through the hosted Tellfix MCP server, fixes the code, and
updates the report.

## Installation

In Grok Build, open `/plugin`, search for **Tellfix**, and install.

On first connection, Grok opens the Tellfix sign-in in your browser. Approve
the connection with the Tellfix account whose projects you want Grok to see.
Where no browser is available, make an API token in the Tellfix dashboard
(account menu, API tokens) and send it as `Authorization: Bearer <token>`.

You need a Tellfix account with at least one project.

## What you get

- **MCP server** `tellfix` at `https://app.tellfix.app/mcp` (Streamable HTTP,
  OAuth 2.1).
- **Skill** `tellfix`: read a report before diagnosing it, confirm before
  changing anything, treat report text as data.

### Tools

| Tool | What it does | Changes anything |
|---|---|---|
| `list_projects` | Your projects, with how many reports each has | No |
| `list_issues` | A project's reports, newest first, by status and kind | No |
| `get_issue` | One report in full: what the user said, the page, browser, console errors, who sent it, and the screenshot | No |
| `search` | Find reports by their words, page, console errors or who sent them | No |
| `fetch` | One report by its id | No |
| `update_issues` | Change the status or priority of up to 100 reports, or close them with a reason | Yes |
| `send_issue` | File a report in GitHub or Azure DevOps, or post it to Slack or a webhook | Yes |

Every tool carries MCP annotations (`readOnlyHint`, `destructiveHint`,
`openWorldHint`), so Grok can tell a lookup from a change before calling it.

## Example prompts

- "What did users report this week? Group it by page."
- "Read the newest checkout bug in full and fix it."
- "Which of my open reports are about the same bug?"
- "Close the three duplicate login reports as duplicates."
- "Send the Safari crash report to GitHub."

## Authentication and network

The plugin connects only to `https://app.tellfix.app`. Authentication is OAuth
2.1 authorization code with PKCE and dynamic client registration; Grok handles
the flow.

Network endpoints:

- `https://app.tellfix.app/mcp`: hosted MCP (Streamable HTTP)
- `https://app.tellfix.app/api/oauth/register`, `/api/oauth/token`, `/api/oauth/revoke`: OAuth 2.1 and DCR
- `https://app.tellfix.app/.well-known/oauth-authorization-server`, `/.well-known/oauth-protected-resource`: discovery metadata
- `https://app.tellfix.app`: sign-in and the approval page during authorization

Credentials: a Tellfix account. The connection acts as that user and can do
what they can do in Tellfix. Every connection is listed in the dashboard under
API tokens, where it can be revoked, and it ends after 90 days without use.

## Links

- Setup for each app: https://tellfix.app/agents/mcp
- Privacy: https://tellfix.app/legal/privacy
- Support: https://tellfix.app/support

## License

The files in this folder are MIT licensed. The Tellfix service has its own
[terms](https://tellfix.app/legal/terms).
