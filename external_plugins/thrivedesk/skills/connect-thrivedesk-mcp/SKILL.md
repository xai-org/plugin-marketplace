---
name: connect-thrivedesk-mcp
description: Connect an AI assistant to a ThriveDesk workspace through the ThriveDesk MCP server, and fix the usual connection errors.
---

# Connect to the ThriveDesk MCP server

Use this skill when a person wants their assistant to work in their ThriveDesk helpdesk.

## What you need

- A ThriveDesk account that belongs to at least one workspace. Any role can connect.
- An assistant that supports remote MCP servers: Claude (web, desktop, mobile and Claude Code), ChatGPT, VS Code or Cursor.
- A browser that is signed in to ThriveDesk. The person approves the connection on a ThriveDesk page, not in the assistant.

There is no API key to make and nothing to install. The connection uses the normal ThriveDesk sign-in.

## Server address

The address is the same for every customer:

```
https://mcp.thrivedesk.com
```

Do not add a path or a key.

## Add the server

- **Claude on the web or desktop:** open Settings, then Connectors. Choose Add custom connector. Name it ThriveDesk and paste the address. Choose Add, then Connect.
- **Claude Code:** run `claude mcp add --transport http thrivedesk https://mcp.thrivedesk.com`. Then type `/mcp`, pick thrivedesk and choose Authenticate.
- **ChatGPT, VS Code, Cursor and other clients:** add a remote (HTTP) MCP server with the address. The client sends the person to ThriveDesk to approve.

## Approve the connection

The approval page shows the person's name and the name of the assistant. The person does three things:

1. Chooses the workspace. A connection works for one workspace only. A second workspace needs a second connection.
2. Chooses the access to grant: Read-only, Standard or Full access. The person can then switch single permissions on or off.
3. Chooses Authorize. Deny cancels the connection and shares nothing.

Tell the person to grant the least access that they need. They can reconnect later with more.

## Check the connection

Ask for something harmless, for example: "List my ThriveDesk inboxes." The reply must show real inbox names.

## Errors

- **No ThriveDesk tools:** the connection was added but not approved. Open the connector again and choose Connect or Authenticate.
- **"Your token was not granted the capability required for this tool":** the person left that permission off. Revoke the connection under Apps, connect again and include it.
- **"Your token is not authorized for this resource":** the person's role does not allow the action, or the conversation is in an inbox that they do not belong to. An administrator must give access.
- **"This request is not scoped to an organization":** the connection lost its workspace. Revoke it and connect again.
- **The approval page does not load:** approval requests expire after ten minutes. Start again from the assistant.
- **A new sign-in request after a long time:** this is normal. Access ends after 90 days without use.

## Limits

An assistant can do up to 60 actions a minute. Each person connects their own assistant. A team-wide connection does not exist. The person can revoke a connection at any time under Apps, then Authorized OAuth Apps.

Source: https://help.thrivedesk.com/en/mcp
