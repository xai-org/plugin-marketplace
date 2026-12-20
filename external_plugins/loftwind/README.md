# Loftwind plugin for Grok Build

Connect Grok Build to [Loftwind](https://loftwind.com), a weekly growth plan
built from a site owner's own Search Console and Analytics data.

## Installation

In Grok Build, open `/plugin`, search for **Loftwind**, and install.

On first connection, Grok opens the Loftwind sign-in page in the browser. Sign
in with a Loftwind account and approve access. Do not paste a token into chat.

## Tools

- `list_projects`: lists the sites in the account (read only)
- `get_weekly_plan`: this week's plan for a site (read only)
- `update_task_status`: marks a plan task done or open
- `check_site`: runs a public check on a site's pages (read only)
- `get_insights`: Search Console, Analytics or Ads figures for a connected site (read only)
- `connect_data_source`: returns a link that starts a Google data source connection

## Authentication

The plugin connects only to `https://api.loftwind.com/mcp`. Authentication is
OAuth 2.1 with PKCE against that host. Clients can register with dynamic client
registration or a client ID metadata document.

Network endpoints:

- `https://api.loftwind.com/mcp`: hosted MCP (streamable HTTP)
- `https://api.loftwind.com/oauth/authorize`, `/oauth/token`, `/oauth/register`: OAuth 2.1
- `https://loftwind.com/panel/connect`: human sign-in and consent

Credentials: a Loftwind account. The access token is short lived, bound to
`https://api.loftwind.com/mcp`, and only accepted there. No API key is stored in
the plugin. Tools only see the signed-in account's own sites.

## License

Proprietary. Use of the hosted MCP is governed by the Loftwind terms at
https://loftwind.com/terms.
