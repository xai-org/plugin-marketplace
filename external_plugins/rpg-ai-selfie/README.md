# RPG AI Selfie for Grok Build

AI RPG character portrait integration via the hosted RPG AI Selfie MCP server. Browse character options, manage selfie pools, generate stylized RPG portraits, and inspect jobs and orders. Sign in with an RPG AI Selfie account over OAuth.

- Website: <https://rpgaiselfie.com>
- Connection & setup guide: <https://rpgaiselfie.com/connect>

## Installation

Once accepted into the xAI marketplace, open `/plugin` in Grok Build, search for
**RPG AI Selfie**, and install. Complete the host's OAuth 2.1 connection flow
with your RPG AI Selfie account. No API key or credentials are bundled in this
plugin.

Try: "List available RPG character options and check my existing selfie pools and recent portrait jobs."

## Components and permissions

This plugin contains a single HTTP MCP configuration (`https://rpgaiselfie.com/mcp`) and asset/metadata
files. It includes no scripts, lifecycle hooks, local binaries, or dependency installation.

- Read-only / inspection tools include: `list_character_options`, `list_selfie_pools`, `list_orders`, `list_recent_jobs`.
- Mutating / execution tools include: `create_selfie_pool`, `add_selfie_to_pool`, `generate_portrait`.

Read tools inspect available character presets, selfie pools, orders, and job status for the connected account. Portrait generation and pool mutation tools may consume credits according to the user's RPG AI Selfie plan.

## Network and authentication

- `https://rpgaiselfie.com/mcp`: hosted Streamable HTTP MCP endpoint.
- `https://rpgaiselfie.com/.well-known/oauth-protected-resource`: OAuth 2.0 Protected Resource Metadata (RFC 9728).
- `https://ikhiarvymqsrnscissqb.supabase.co/auth/v1/.well-known/oauth-authorization-server`: OAuth 2.1 authorization server metadata with Dynamic Client Registration and PKCE (`S256`).
- Terms of Service: <https://rpgaiselfie.com/terms-and-conditions>
- Privacy Policy: <https://rpgaiselfie.com/privacy-policy>

An authenticated account on the service is required; OAuth tokens are managed by the MCP host (no credentials or API keys are bundled in this plugin). This submission was statically validated against the marketplace
schema; end-to-end OAuth and tool execution can be tested against `https://rpgaiselfie.com/mcp`
during review (contact `mcp@peacekeeper.com` if a review test account is needed).

## Ownership and license

Operated by [Peacekeeper Enterprises, LLC](https://www.peacekeeper.com/) (contact: `mcp@peacekeeper.com`).
See also [Peacekeeper Featured Builds](https://www.peacekeeper.com/featured-builds).

The vendored plugin manifest and configuration files in this directory are licensed under the
MIT License ([`LICENSE`](./LICENSE)); use of the hosted service is governed by the service's
[Terms](https://rpgaiselfie.com/terms-and-conditions) and [Privacy Policy](https://rpgaiselfie.com/privacy-policy).

## Updating the submission

Keep this directory in sync with `external_plugins/rpg-ai-selfie` in `xai-org/plugin-marketplace`.
After edits, run `python3 scripts/generate-plugin-index.py`,
`python3 scripts/validate-catalog.py`, and `python3 scripts/generate-plugin-index.py --check`.
