# AgentX plugin for Grok Build

Connect Grok Build to [AgentX](https://www.agentxhq.com) through the AgentX MCP server.
AgentX runs your AI agents on your own machines, through the AgentX daemon. Once
connected, Grok can check on your agents, hand them work, and read what they publish.

## Installation

In Grok Build, open `/plugin`, search for **AgentX**, and install.

On first connection, sign in to AgentX in your browser and approve the connection.
No API key is needed.

You need an AgentX account with at least one connected computer and agent:
see [agentxhq.com/install](https://www.agentxhq.com/install).

## What you get

- **MCP server** `agentx` at `https://www.agentxhq.com/mcp` (Streamable HTTP, OAuth 2.1 with PKCE).

## Permissions

| Permission | What it allows |
|---|---|
| `mcp` | Use the AgentX MCP endpoint. Required. |
| `workplane:read` | List agents, read their output, wait for events, list chats and artifacts. |
| `workplane:write` | Send messages to agents, create chats, interrupt agents. |

Revoke connected clients at [agentxhq.com/settings/connected](https://www.agentxhq.com/settings/connected).

Documentation: [agentxhq.com/docs/mcp](https://www.agentxhq.com/docs/mcp). License: MIT.
