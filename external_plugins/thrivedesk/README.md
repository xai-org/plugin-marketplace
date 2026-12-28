# ThriveDesk for Grok Build

Official ThriveDesk plugin. It connects Grok Build to the hosted ThriveDesk MCP server, so you can search, reply to, tag, assign and report on your ThriveDesk help desk conversations.

ThriveDesk is a help desk and shared inbox for small and growing teams.

## Server

- URL: `https://mcp.thrivedesk.com`
- Transport: Streamable HTTP
- Auth: OAuth 2.1 with your normal ThriveDesk sign-in. No API key.
- Plan: ThriveDesk Standard or Unlimited

## Connect

Install the plugin, then start a ThriveDesk request. A browser window opens on ThriveDesk. Sign in, pick one workspace and an access preset (Read-only, Standard or Full), and approve.

Test with: "List my ThriveDesk inboxes." Real inbox names mean it works.

## Skills

- `connect-thrivedesk-mcp`: connect an assistant to a workspace and fix connection errors.
- `triage-thrivedesk-conversations`: find, read, tag, assign and move conversations.
- `reply-to-thrivedesk-customers`: draft, schedule or send replies safely.
- `report-on-thrivedesk-helpdesk`: pull conversation and agent reports for a date range.

## Network and credentials

The plugin calls only `https://mcp.thrivedesk.com`. Sign-in uses OAuth in the browser. The plugin runs no scripts and reads no local files or environment variables.

## Support

Setup guide: https://help.thrivedesk.com/en/mcp
Email: help@thrivedesk.com
