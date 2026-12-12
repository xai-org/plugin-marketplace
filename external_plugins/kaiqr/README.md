# KaiQR plugin for Grok Build

Connect Grok Build to [KaiQR](https://kaiqr.com), dynamic QR codes you can change
after printing. Create QR codes, change where a printed code points, pause or resume
codes, and read scan statistics through the hosted KaiQR MCP server.

## Installation

In Grok Build, open `/plugin`, search for **KaiQR**, and install.

On first connection, Grok opens the KaiQR sign-in in your browser. Sign in (or create
an account), approve access on the consent screen, and you're connected. No API key
is needed and nothing should be pasted into chat. Connecting requires KaiQR Premium
($4.99/month; new subscribers get a 1-day free trial with a card, cancel anytime);
accounts without a plan are offered checkout during sign-in.

## What you get

- **MCP server** `kaiqr` at `https://api.kaiqr.com/mcp/account` (Streamable HTTP,
  OAuth 2.1).
- **Skill** `kaiqr`: how to use the KaiQR tools well (look codes up before acting,
  edit the existing code instead of creating a new one, explain pausing, use SVG for
  print).

### Tools

| Area | Tools |
|---|---|
| Account | `get_account` |
| QR codes (read) | `list_qr_codes`, `get_qr_code` |
| Scan stats | `get_scan_stats` (by day, country and device, up to 365 days) |
| QR codes (write) | `create_qr_code` (website, Wi-Fi, vCard, WhatsApp, email, SMS), `update_qr_destination`, `rename_qr_code`, `pause_qr_code`, `resume_qr_code` |

There is no delete tool. Every tool carries MCP annotations (`title`, `readOnlyHint`,
`destructiveHint`, `idempotentHint`, `openWorldHint`).

## Example prompts

- "Make a QR code for https://example.com/menu called Table menu."
- "Change where my Table menu QR code points to https://example.com/winter-menu."
- "How many scans did my QR codes get this week, and from which countries?"
- "Pause my Summer flyer QR code."
- "Which of my QR codes are active, and where does each one point?"

## Authentication and network

The plugin connects only to KaiQR. Authentication is OAuth 2.1 authorization code
with PKCE (S256); clients register via Client ID Metadata Documents or dynamic client
registration. Grok handles the flow.

Network endpoints:

- `https://api.kaiqr.com/mcp/account`: hosted MCP (Streamable HTTP)
- `https://api.kaiqr.com/api/auth/oauth2/authorize`, `/token`, `/register`, `/revoke`: OAuth 2.1 + DCR
- `https://api.kaiqr.com/.well-known/oauth-authorization-server`, `/.well-known/oauth-protected-resource/mcp/account`: discovery metadata
- `https://api.kaiqr.com/v1/qr/<code>.png|.svg`: QR images
- `https://kaiqr.com`: human sign-in, checkout and consent screen during authorization

Credentials: a KaiQR account. Access tokens are scoped to that account's workspace and
sent as `Authorization: Bearer` on `/mcp/account`. Disconnect from Grok to revoke.

## Support

support@kaiqr.com · [Privacy](https://kaiqr.com/legal/privacy) · [Terms](https://kaiqr.com/legal/terms)

KaiQR, LLC · 1111B S Governors Ave, Ste 56166 · Dover, DE 19904, US

## License

MIT
