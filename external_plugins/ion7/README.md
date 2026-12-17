# ion7 for Grok Build

AI full-stack web and Expo mobile app builder via the hosted ion7 MCP server. List runtimes and projects, create apps, approve plans, check build progress, inspect previews, and publish projects. Sign in with an ion7 account over OAuth.

- Website: <https://ion7.com>
- Connection & setup guide: <https://ion7.com/connect>
- Additional docs: <https://ion7.com/docs/agent-integrations>

## Installation

Once accepted into the xAI marketplace, open `/plugin` in Grok Build, search for
**ion7**, and install. Complete the host's OAuth 2.1 connection flow
with your ion7 account. No API key or credentials are bundled in this
plugin.

Try: "List available ion7 runtimes and inspect my existing projects, build progress, and preview URLs."

## Components and permissions

This plugin contains a single HTTP MCP configuration (`https://ion7.com/mcp`) and asset/metadata
files. It includes no scripts, lifecycle hooks, local binaries, or dependency installation.

- Read-only / inspection tools include: `list_runtimes`, `list_my_projects`, `get_my_project_summary`, `get_build_progress`, `get_preview`.
- Mutating / execution tools include: `create_project`, `send_message`, `ask_project`, `approve_plan`, `publish_project`.

Read tools list available runtimes and inspect projects, build status, and previews belonging to the connected ion7 account. Write actions create, modify, approve, or publish hosted app projects on explicit user request.

## Network and authentication

- `https://ion7.com/mcp`: hosted Streamable HTTP MCP endpoint.
- `https://ion7.com/.well-known/oauth-protected-resource`: OAuth 2.0 Protected Resource Metadata (RFC 9728).
- `https://gxujhxtlfivbkeawbxup.supabase.co/auth/v1/.well-known/oauth-authorization-server`: OAuth 2.1 authorization server metadata with Dynamic Client Registration and PKCE (`S256`).
- Terms of Service: <https://ion7.com/terms>
- Privacy Policy: <https://ion7.com/privacy>

An authenticated account on the service is required; OAuth tokens are managed by the MCP host (no credentials or API keys are bundled in this plugin). This submission was statically validated against the marketplace
schema; end-to-end OAuth and tool execution can be tested against `https://ion7.com/mcp`
during review (contact `mcp@peacekeeper.com` if a review test account is needed).

## Ownership and license

Operated by [Peacekeeper Enterprises, LLC](https://www.peacekeeper.com/) (contact: `mcp@peacekeeper.com`).
See also [Peacekeeper Featured Builds](https://www.peacekeeper.com/featured-builds).

The vendored plugin manifest and configuration files in this directory are licensed under the
MIT License ([`LICENSE`](./LICENSE)); use of the hosted service is governed by the service's
[Terms](https://ion7.com/terms) and [Privacy Policy](https://ion7.com/privacy).

## Updating the submission

Keep this directory in sync with `external_plugins/ion7` in `xai-org/plugin-marketplace`.
After edits, run `python3 scripts/generate-plugin-index.py`,
`python3 scripts/validate-catalog.py`, and `python3 scripts/generate-plugin-index.py --check`.
