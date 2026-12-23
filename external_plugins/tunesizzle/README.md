# TuneSizzle for Grok Build

AI music and music video integration via the hosted TuneSizzle MCP server. Search public songs, inspect tracks, manage your song library, and generate songs and music videos. Sign in with a TuneSizzle account over OAuth.

- Website: <https://tunesizzle.com>
- Connection & setup guide: <https://tunesizzle.com/connect>

## Installation

Once accepted into the xAI marketplace, open `/plugin` in Grok Build, search for
**TuneSizzle**, and install. Complete the host's OAuth 2.1 connection flow
with your TuneSizzle account. No API key or credentials are bundled in this
plugin.

Try: "Search public TuneSizzle songs or list my tracks, then draft a song prompt and generate a new track."

## Components and permissions

This plugin contains a single HTTP MCP configuration (`https://tunesizzle.com/mcp`) and asset/metadata
files. It includes no scripts, lifecycle hooks, local binaries, or dependency installation.

- Read-only / inspection tools include: `search_public_songs`, `get_song`, `list_my_songs`.
- Mutating / execution tools include: `generate_song`, `generate_music_video`.

Read tools search public tracks and list songs owned by the connected account. Generation tools (`generate_song`, `generate_music_video`) run server-side jobs and may consume account generation credits according to the user's plan.

## Network and authentication

- `https://tunesizzle.com/mcp`: hosted Streamable HTTP MCP endpoint.
- `https://tunesizzle.com/.well-known/oauth-protected-resource`: OAuth 2.0 Protected Resource Metadata (RFC 9728).
- `https://pdqbudpbnumcpctwzuqe.supabase.co/auth/v1/.well-known/oauth-authorization-server`: OAuth 2.1 authorization server metadata with Dynamic Client Registration and PKCE (`S256`).
- Terms of Service: <https://tunesizzle.com/terms>
- Privacy Policy: <https://tunesizzle.com/privacy>

An authenticated account on the service is required; OAuth tokens are managed by the MCP host (no credentials or API keys are bundled in this plugin). This submission was statically validated against the marketplace
schema; end-to-end OAuth and tool execution can be tested against `https://tunesizzle.com/mcp`
during review (contact `mcp@peacekeeper.com` if a review test account is needed).

## Ownership and license

Operated by [Peacekeeper Enterprises, LLC](https://www.peacekeeper.com/) (contact: `mcp@peacekeeper.com`).
See also [Peacekeeper Featured Builds](https://www.peacekeeper.com/featured-builds).

The vendored plugin manifest and configuration files in this directory are licensed under the
MIT License ([`LICENSE`](./LICENSE)); use of the hosted service is governed by the service's
[Terms](https://tunesizzle.com/terms) and [Privacy Policy](https://tunesizzle.com/privacy).

## Updating the submission

Keep this directory in sync with `external_plugins/tunesizzle` in `xai-org/plugin-marketplace`.
After edits, run `python3 scripts/generate-plugin-index.py`,
`python3 scripts/validate-catalog.py`, and `python3 scripts/generate-plugin-index.py --check`.
