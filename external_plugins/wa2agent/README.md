# wa2agent for Grok Build

[wa2agent](https://wa2agent.link) gives Grok Build read-only access to the WhatsApp chats you choose, through the hosted MCP server at `https://wa2agent.link/mcp`.

## What it does

- Two read-only tools: `list_chats` and `get_messages`.
- It cannot send WhatsApp messages.
- You choose which chats to share in your wa2agent vault, and can change or revoke that at any time.

## Setup

1. Create a vault at https://wa2agent.link, link WhatsApp from your phone (as a linked device, like WhatsApp Web) and choose the chats to share.
2. Install this plugin and start `grok`.
3. On first connect, Grok Build opens a browser window. Approve the connection there, on your own computer.
4. Ask: "List my shared WhatsApp chats."

Full guide: https://wa2agent.link/connect/grok-build

## Network endpoints and credentials

- `https://wa2agent.link/mcp` and `https://wa2agent.link/oauth/*`: MCP server and OAuth 2.1 sign-in (dynamic client registration, PKCE S256, loopback redirect).
- Your vault at `https://vault-<id>.wa2agent.link`: the approval page opened in your browser.
- No API keys or environment variables are needed. Grok Build stores the OAuth tokens it receives.

No scripts, hooks, skills or binaries are bundled; the plugin only declares the remote MCP server.

## Privacy

Message text is stored encrypted. When you approve the connection, your vault opens message text for this connection and sends it to Grok Build. Details: https://wa2agent.link/privacy

Disclosure: wa2agent is built and run by Roy Rosenfeld (info@wa2agent.link).
