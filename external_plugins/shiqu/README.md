# Shiqu plugin for Grok Build

Connect Grok Build to [识趣 / Shiqu](https://www.shiqu.net/mcp) — a Chinese community for discovering newly launched tech products.

## Installation

In Grok Build, open `/plugin`, search for **Shiqu**, and install.

## Tools

- `list_top` — read daily, weekly, or monthly Shiqu product rankings.
- `get_product` — read details for a published product by ID.
- `search` — search Shiqu products by name, description, or website.
- `draft_product` and `submit_product` — optional OAuth-authorized tools for drafting and submitting a product listing.

## Authentication

The plugin connects only to the hosted MCP endpoint `https://www.shiqu.net/api/mcp` (Streamable HTTP).

Read-only tools (`list_top`, `get_product`, `search`) are public and require no account or token. When a write tool is used, an OAuth-capable client discovers Shiqu's OAuth 2.1 authorization server from the `401` response and opens the Shiqu authorization page. A bearer token with the `submit` scope can also be configured manually; tokens should be kept out of committed config files and chat transcripts.

Network endpoints:

- `https://www.shiqu.net/api/mcp` — hosted MCP (Streamable HTTP)
- `https://www.shiqu.net/.well-known/oauth-protected-resource` — OAuth protected-resource metadata
- `https://www.shiqu.net/.well-known/oauth-authorization-server` — OAuth authorization-server metadata
- `https://www.shiqu.net/oauth/authorize`, `https://www.shiqu.net/api/oauth/token`, `https://www.shiqu.net/api/oauth/register` — OAuth 2.1 + PKCE + dynamic client registration

## License

MIT. The hosted MCP service is operated by Shiqu; source and metadata are in the public repository https://github.com/reenva/shiqu-MCP.