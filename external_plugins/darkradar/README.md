# Dark Radar plugin for Grok Build

Connect Grok Build to [Dark Radar](https://darkradar.com), a threat intelligence platform
focused on infostealer data and leaked credentials. The plugin uses the hosted Dark Radar
MCP server.

## Installation

In Grok Build, open `/plugin`, search for **Dark Radar**, and install.

On first connection, Grok opens the Dark Radar sign-in page in your browser. Sign in with
your Dark Radar account and approve the requested access. No API key is needed and nothing
should be pasted into chat.

## What you get

- **MCP server** `darkradar` at `https://mcp.darkradar.com/mcp` (Streamable HTTP, OAuth 2.1).
- **Skill** `darkradar`: how to choose and combine the Dark Radar tools.

### Tools

| Area | Tools |
|---|---|
| Threat intelligence glossary | `glossary_search`, `glossary_get_term` |
| Infostealer families | `malware_list_families`, `malware_get_family` |
| Threat actors | `threat_actor_search`, `threat_actor_get` |
| Vulnerabilities (CVE, CISA KEV, EPSS) | `vulnerability_list`, `vulnerability_get` |
| Case studies | `academy_list_cases`, `academy_get_case` |
| Published reports | `reports_list`, `report_get` |
| Integrations and products | `integrations_list`, `products_list`, `product_get` |
| Organization data (requires a Dark Radar Intelligence subscription) | leak events, reports, inventory, scans, protected assets and brand mentions (`corporate_*`, `ti_*`) |

The server lists only the tools your account can use. Organization tools are scoped to the
signed-in user's organization and role. Every tool carries MCP annotations (`readOnlyHint`,
`destructiveHint`, `idempotentHint`); tools that change data are marked as such.

## Example prompts

- "Which infostealer families are most active right now, and what do they steal?"
- "Is CVE-2024-3400 in the CISA KEV list, and what is its EPSS score?"
- "Give me a profile of the LockBit group: aliases, targeted sectors, related malware."
- "Show this month's new leak events for our organization."

## Authentication and network

The plugin connects only to Dark Radar hosts. Authentication is OAuth 2.1 authorization
code with PKCE and dynamic client registration; Grok handles the flow.

Network endpoints:

- `https://mcp.darkradar.com/mcp`: hosted MCP (Streamable HTTP)
- `https://mcp.darkradar.com/.well-known/oauth-protected-resource`, `/.well-known/oauth-authorization-server`: discovery metadata
- `https://api.darkradar.com/api/public/oauth/authorize`, `/token`, `/register`, `/revoke`: OAuth 2.1 + DCR

Credentials: a Dark Radar account. Access tokens are scoped to the account and the scopes
approved on the consent screen. The plugin stores no API key and requests no filesystem
or shell access.

## Local server

The same public tools ship as the [`darkradar-mcp`](https://www.npmjs.com/package/darkradar-mcp)
npm package over stdio, using a Dark Radar API key. See the
[MCP documentation](https://docs.darkradar.com/docs/mcp/).

## License

MIT for the files in this plugin. Use of the hosted MCP server is governed by the
[Dark Radar terms of use](https://darkradar.com/legal/terms-of-use) and
[privacy policy](https://darkradar.com/legal/privacy-policy).
