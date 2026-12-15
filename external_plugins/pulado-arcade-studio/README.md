# Pulado Arcade Studio for Grok Build

Arcade and HTML5 game studio integration via the hosted Pulado Arcade Studio MCP server. List and inspect games, scenes, mechanics, mods, and studio chat history, and build or modify browser games. Sign in with a Pulado account over OAuth.

- Website: <https://www.pulado.com>
- Connection & setup guide: <https://www.pulado.com/connect>

## Installation

Once accepted into the xAI marketplace, open `/plugin` in Grok Build, search for
**Pulado Arcade Studio**, and install. Complete the host's OAuth 2.1 connection flow
with your Pulado Arcade Studio account. No API key or credentials are bundled in this
plugin.

Try: "List my Pulado Arcade Studio games and inspect a game's scene graph, mods, and mechanics."

## Components and permissions

This plugin contains a single HTTP MCP configuration (`https://www.pulado.com/mcp`) and asset/metadata
files. It includes no scripts, lifecycle hooks, local binaries, or dependency installation.

- Read-only / inspection tools include: `list_games`, `get_game`, `describe_game`, `describe_mods`, `describe_scene`, `describe_mechanics`, `get_chat`.
- Mutating / execution tools include: Game editing, mod, scene, and publishing tools (35 total MCP tools).

Read tools list and inspect games, scenes, mechanics, mods, and chat history for the connected account. Editing and publishing tools modify or publish games in the user's Pulado Arcade Studio account on explicit user request.

## Network and authentication

- `https://www.pulado.com/mcp`: hosted Streamable HTTP MCP endpoint.
- `https://www.pulado.com/.well-known/oauth-protected-resource`: OAuth 2.0 Protected Resource Metadata (RFC 9728).
- `https://fpbsacuqptkezjjxdmqf.supabase.co/auth/v1/.well-known/oauth-authorization-server`: OAuth 2.1 authorization server metadata with Dynamic Client Registration and PKCE (`S256`).
- Terms of Service: <https://www.pulado.com/terms>
- Privacy Policy: <https://www.pulado.com/privacy>

An authenticated account on the service is required; OAuth tokens are managed by the MCP host (no credentials or API keys are bundled in this plugin). This submission was statically validated against the marketplace
schema; end-to-end OAuth and tool execution can be tested against `https://www.pulado.com/mcp`
during review (contact `mcp@peacekeeper.com` if a review test account is needed).

## Ownership and license

Operated by [Peacekeeper Enterprises, LLC](https://www.peacekeeper.com/) (contact: `mcp@peacekeeper.com`).
See also [Peacekeeper Featured Builds](https://www.peacekeeper.com/featured-builds).

The vendored plugin manifest and configuration files in this directory are licensed under the
MIT License ([`LICENSE`](./LICENSE)); use of the hosted service is governed by the service's
[Terms](https://www.pulado.com/terms) and [Privacy Policy](https://www.pulado.com/privacy).

## Updating the submission

Keep this directory in sync with `external_plugins/pulado-arcade-studio` in `xai-org/plugin-marketplace`.
After edits, run `python3 scripts/generate-plugin-index.py`,
`python3 scripts/validate-catalog.py`, and `python3 scripts/generate-plugin-index.py --check`.
