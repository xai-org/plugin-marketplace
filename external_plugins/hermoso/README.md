# Hermoso for Grok Build

Connect Grok Build to [Hermoso](https://hermoso.ai), an AI ad generator and marketing agent.
Research the ads competitors are running, make finished image and video ads with your
brand's real products, post and schedule to your own social accounts, and build campaigns
on your own Meta, Google and TikTok ad accounts.

## Installation

In Grok Build, open `/plugin`, search for **Hermoso**, and install.

On first connection, Grok opens the Hermoso sign-in in your browser. A free account works.
No API key is bundled in this plugin and nothing should be pasted into chat.

Try:

- "Use Hermoso to find the competitors of allbirds.com and show the ads they run."
- "Use Hermoso to make a square image ad for my brand from hermoso.ai."
- "Use Hermoso to schedule this video to my TikTok for tomorrow at 9am."

## Components and permissions

This plugin contains one HTTP MCP connection (`hermoso`) and one workflow skill (`hermoso`).
It has no scripts, lifecycle hooks, local executables or dependency installation, and it
requests no filesystem or shell access.

Tools act only on the signed-in account and the brand workspaces it can access. Anything
that publishes, spends or deletes is shown to the user first and runs only after they
approve, and ads are created paused. Generation and research use credits from the user's
Hermoso account; each tool reply states what it used.

## Network and authentication

The plugin connects only to `https://app.hermoso.ai`.

- `https://app.hermoso.ai/mcp`: hosted MCP (Streamable HTTP)
- `https://app.hermoso.ai/.well-known/oauth-protected-resource/mcp` and
  `https://app.hermoso.ai/.well-known/oauth-authorization-server`: discovery metadata
- `https://app.hermoso.ai/oauth/authorize`, `/oauth/token`, `/oauth/register`:
  OAuth 2.1 authorization code with PKCE and dynamic client registration; Grok handles the flow
- `https://assets.hermoso.ai`: download URLs for the images and videos the user asked for

Credentials: a Hermoso account. The access token is sent as `Authorization: Bearer` on
`/mcp` and is scoped to that account. Social and ad accounts are connected by the user
inside Hermoso; their tokens stay on Hermoso's servers and never reach the plugin.

## Focused endpoints

The full server carries every tool. Hosts that prefer a smaller tool list can point
`.mcp.json` at one job instead: `/mcp/s/app-research` (ad research), `/mcp/social`
(posting and scheduling) or `/mcp/ads` (paid campaigns), all on `https://app.hermoso.ai`.

## License

MIT for the files in this plugin. Use of the hosted MCP server is governed by the
[Hermoso terms](https://hermoso.ai/terms) and [privacy policy](https://hermoso.ai/privacy).
