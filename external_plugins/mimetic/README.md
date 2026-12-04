# Mimetic plugin for Grok Build

Connects Grok Build to [Mimetic](https://trymimetic.com): website and Shopify
store audits with prioritized findings, plus the site's GA4, Search Console,
ad performance, visitor-friction insights and A/B test results.

## Installation

In Grok Build, open `/plugin`, search for **Mimetic**, and install.

On first connection, Grok opens Mimetic sign-in in the browser. No API key is
pasted into chat or stored in the plugin. Then ask things like:

- "Scan example.com and list the top findings."
- "What changed in my traffic and revenue this week?"
- "Which Search Console queries lost clicks this month?"

## What it loads

The plugin connects to the `diagnose` and `data` toolsets only (audits,
findings, recordings insights, analytics and ad queries). Setup and billing
tools are not loaded. A read-only (`mcp:read`) sign-in only sees read tools.
Full tool list: https://trymimetic.com/docs/mcp

## Authentication and network endpoints

- `https://mcp.trymimetic.com/mcp` — hosted MCP (streamable HTTP)
- `https://trymimetic.com/api/mim/oauth/authorize`, `/token`, `/register`,
  `/revoke` — OAuth 2.1 with PKCE (S256) and dynamic client registration

Credentials: a Mimetic account. Tools operate only on sites that account can
access. Access tokens last an hour and refresh automatically.

## Privacy and support

- Privacy: https://trymimetic.com/privacy
- Terms: https://trymimetic.com/terms
- Support: https://trymimetic.com/support

## License

MIT for the files in this directory. Use of the hosted service is governed by
Mimetic's terms.
