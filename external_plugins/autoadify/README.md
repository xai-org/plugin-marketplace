# Autoadify plugin for Grok Build

Connect Grok Build to [Autoadify](https://autoadify.com): schedule and publish
social media posts to Instagram, Facebook, TikTok, LinkedIn, X, YouTube, Threads
and Bluesky, write posts from the products synced from your store (Shopify,
WooCommerce, Wix, Square and others), manage your media library, and generate
AI images and videos for posts.

## Installation

In Grok Build, open `/plugin`, search for **Autoadify**, and install.

On first connection, Grok opens Autoadify sign-in in the browser. Sign in with
your Autoadify account and approve the requested access (read, generate,
publish). Do not paste an API key into chat.

Requires an Autoadify Pro, Team or Enterprise plan, with at least one social
account connected in Autoadify.

## Authentication

The plugin connects only to `https://mcp.autoadify.com/mcp`. Authentication is
OAuth 2.1 (dynamic client registration + PKCE S256) against that host.

Network endpoints:

- `https://mcp.autoadify.com/mcp`: hosted MCP (streamable HTTP)
- `https://mcp.autoadify.com/oauth/authorize`, `/oauth/token`, `/oauth/register`, `/oauth/revoke`: OAuth 2.1 + DCR
- `https://app.autoadify.com/oauth/consent`: human sign-in and consent

Credentials: an Autoadify account. The access token is a short-lived (1 hour)
Autoadify key sent as `Authorization: Bearer` on `/mcp`, refreshed with a
rotating refresh token. No API key is stored in the plugin. Social network
tokens stay in Autoadify and are never returned to the client. Access can be
revoked any time in Autoadify under Settings → API & MCP.

Docs: https://docs.autoadify.com/mcp/overview · Support: support@autoadify.com

## License

Proprietary. Use of the hosted MCP is governed by the
[Autoadify terms](https://autoadify.com/terms) and
[privacy policy](https://autoadify.com/privacy).
