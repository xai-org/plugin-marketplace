# MuseOn Social Growth plugin for Grok Build

Connect Grok Build to [MuseOn](https://www.museon.ai) — social media research, ad
intelligence, creator discovery, video hook analysis, UGC production briefs,
authorized publishing, and campaign analytics.

## Installation

In Grok Build, open `/plugin`, search for **museon-social-growth**, and install.

On first connection, Grok opens MuseOn sign-in in your browser. Sign in with your
MuseOn account and select the organization to authorize. Do not paste API keys or
tokens into chat.

## Capabilities

- **Market research** — Discover competitors, trending formats, and creators across
  TikTok, Instagram, YouTube, and Xiaohongshu, plus audience comment analysis.
- **Ad intelligence** — Search Meta and TikTok ad creatives and compare messaging
  and creative formats.
- **Content creation** — Search video hooks, break down reference videos into
  timecoded blueprints, and draft hooks, scripts, and shot lists.
- **Creator marketing** — Discover creators and prepare shareable UGC briefs.
- **Publishing and engagement** — Schedule or publish to connected authorized
  accounts and configure Instagram/Facebook auto-DM rules (write actions require
  explicit confirmation).
- **Analytics and reporting** — Track campaigns, diagnose performance issues, and
  generate shareable reports.

## Authentication & Network Endpoints

The plugin connects only to `https://mcp.museon.ai/mcp?toolset=ugc-ops` using
OAuth 2.1 Dynamic Client Registration (DCR) with PKCE (`S256`).

Network endpoints:

- `https://mcp.museon.ai/mcp?toolset=ugc-ops` — hosted MCP (Streamable HTTP)
- `https://mcp.museon.ai/.well-known/oauth-protected-resource/mcp` — OAuth protected resource metadata
- `https://mcp.museon.ai/.well-known/oauth-authorization-server` — OAuth authorization server metadata
- `https://mcp.museon.ai/oauth/register`, `/oauth/authorize`, `/oauth/token`, `/oauth/revoke` — OAuth 2.1 + DCR + PKCE
- `https://www.museon.ai/oauth/consent` — human sign-in and organization authorization

No API key or secret is stored in the plugin. All tool calls are scoped to the
authorized MuseOn organization, credit-consuming research supports `dry_run: true`
estimates first, and mutating writes require explicit confirmation.

## Privacy & License

- Documentation: https://www.museon.ai/docs/mcp
- Privacy Policy: https://www.museon.ai/privacy
- Terms of Service: https://www.museon.ai/terms

Proprietary. Use of the hosted MuseOn MCP service is governed by MuseOn's Terms
of Service.
