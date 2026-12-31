# Compartilha AI plugin for Grok Build

Connect Grok to [Compartilha AI](https://compartilha-ai.com), a Brazilian social media
scheduler. Upload images and videos, publish now or schedule posts (feed posts, Reels,
Stories, carousels) to **Instagram, TikTok, YouTube, Threads, Pinterest and Bluesky**,
check delivery per account, cancel scheduled posts and read post metrics, all through
the hosted Compartilha AI MCP server.

## Installation

In Grok Build, open `/plugin` (or `/marketplace`), search for **Compartilha AI**, and
install. Availability in the marketplace depends on xAI review.

On first connection, Grok opens the Compartilha AI sign-in in your browser. Sign in,
choose which workspaces Grok may use and approve the permissions. No API key is needed
and nothing should be pasted into chat.

Grok Bot users can also add the server directly: **Connect apps → Add a custom
connector → Remote HTTPS** with `https://api.compartilha-ai.com/mcp`.

## What you get

- **MCP server** `compartilha-ai` at `https://api.compartilha-ai.com/mcp`
  (Streamable HTTP, OAuth 2.1 + PKCE + Dynamic Client Registration).
- **Skill** `compartilha-ai`: the publishing workflow (channels → media → post →
  status), timezone handling, TikTok consent rules, Pinterest board requirement, plan
  limits, and confirm-before-publish/cancel.

The plugin ships **no scripts, hooks, commands, agents or LSP servers**, and requests
no filesystem or shell access. It only declares one remote MCP server and one skill.

### Tools

| Tool | Scope | What it does |
|---|---|---|
| `whoami` | — | User, active workspace, scopes, timezone and plan limits (including trial end) |
| `list_workspaces` | — | Workspaces allowed for this connection and the default one |
| `list_accounts` | `accounts:read` | Connected channels with status, `publishReady` and publishing hints |
| `get_tiktok_posting_options` | `accounts:read` | Current audience, interaction and max video duration options for a TikTok account |
| `start_platform_connect` | `accounts:connect` | Link to connect a new channel to the workspace |
| `create_media_upload` | `media:write` | Upload URL (HTTP PUT) for an image or video |
| `upload_media_from_url` | `media:write` | Import an image or video from a public URL (private/local URLs are refused) |
| `create_post` | `posts:write` | Publish now or schedule a post, including carousels, to one or more accounts |
| `list_posts` | `posts:read` | List posts with filters and show which can be cancelled |
| `list_post_performance` | `analytics:read` | Saved metrics for recently published posts, per destination |
| `get_post_status` | `posts:read` | Status of a post and of each destination |
| `cancel_post` | `posts:write` | Cancel a scheduled post that has not been published yet |

## Example prompts

- "List my connected channels on Compartilha AI."
- "Post this video to Instagram Reels and TikTok now with the caption …"
- "Schedule this carousel on Instagram and Threads for Friday 9am São Paulo time."
- "Agende este vídeo no YouTube para amanhã às 18h (horário de Brasília)."
- "What's the status of my last post?"

## Authentication and network

Authentication is OAuth 2.1 authorization code with PKCE (S256) and dynamic client
registration; Grok handles the flow and stores the tokens. You approve individual
permissions and workspaces on the consent screen and can revoke access at any time in
**Settings → AI agents** (Configurações → Agentes de IA) in the Compartilha AI dashboard.

Network endpoints:

- `https://api.compartilha-ai.com/mcp`: hosted MCP server (Streamable HTTP)
- `https://api.compartilha-ai.com/.well-known/oauth-protected-resource/mcp`: protected resource metadata
- `https://api.compartilha-ai.com/.well-known/oauth-authorization-server`: authorization server metadata
- `https://app.compartilha-ai.com`: human sign-in and consent screen during authorization
- Media upload URLs returned by `create_media_upload` (the file is sent with HTTP PUT)

Credentials: a Compartilha AI account. Social network tokens stay in Compartilha AI
and are never exposed to Grok. The plugin stores no API key or secret.

## Requirements

- A Compartilha AI account on a paid plan: **Starter** (R$ 19,90/month or R$ 199,90/year,
  1 scheduled post at a time) or **Pro** (R$ 39,90/month or R$ 399,90/year, unlimited
  scheduling). The 7-day trial (card required) also grants access; the Free plan
  (up to 3 free posts, no card) does not include MCP.
- At least one channel connected in the workspace you approve.
- Pricing: https://compartilha-ai.com/en/pricing/

## License

MIT for the files in this plugin (see [LICENSE](LICENSE)). The Compartilha AI service
and hosted MCP server are proprietary and governed by the
[Terms of Service](https://compartilha-ai.com/en/terms-of-service/) and
[Privacy Policy](https://compartilha-ai.com/en/privacy-policy/).

## Support

- Docs: https://compartilha-ai.com/en/docs/grok/ and https://compartilha-ai.com/en/docs/mcp/
- Email: contato@compartilha-ai.com
