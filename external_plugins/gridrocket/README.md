# GridRocket for Grok Build

Cloud GPU and VPS hosting integration via the hosted GridRocket MCP server. Inspect hosting plans, list instances, and launch, reboot, or destroy servers. Sign in with a GridRocket account over OAuth.

- Website: <https://gridrocket.dev>
- Connection & setup guide: <https://gridrocket.dev/connect>

## Installation

Once accepted into the xAI marketplace, open `/plugin` in Grok Build, search for
**GridRocket**, and install. Complete the host's OAuth 2.1 connection flow
with your GridRocket account. No API key or credentials are bundled in this
plugin.

Try: "List available GridRocket server plans and check the status of my active instances."

## Components and permissions

This plugin contains a single HTTP MCP configuration (`https://gridrocket.dev/mcp`) and asset/metadata
files. It includes no scripts, lifecycle hooks, local binaries, or dependency installation.

- Read-only / inspection tools include: `list_plans`, `list_my_servers`.
- Mutating / execution tools include: `launch/provision`, `reboot`, destroy server lifecycle actions.

Read tools list plans and servers belonging to the connected account. Server lifecycle actions (launching, rebooting, or destroying instances) modify live cloud infrastructure and billing state, so invoke them only on explicit user request.

## Network and authentication

- `https://gridrocket.dev/mcp`: hosted Streamable HTTP MCP endpoint.
- `https://gridrocket.dev/.well-known/oauth-protected-resource`: OAuth 2.0 Protected Resource Metadata (RFC 9728).
- `https://ytlusyqxrcdpheegtypn.supabase.co/auth/v1/.well-known/oauth-authorization-server`: OAuth 2.1 authorization server metadata with Dynamic Client Registration and PKCE (`S256`).
- Terms of Service: <https://gridrocket.dev/terms>
- Privacy Policy: <https://gridrocket.dev/privacy>

An authenticated account on the service is required; OAuth tokens are managed by the MCP host (no credentials or API keys are bundled in this plugin). This submission was statically validated against the marketplace
schema; end-to-end OAuth and tool execution can be tested against `https://gridrocket.dev/mcp`
during review (contact `mcp@peacekeeper.com` if a review test account is needed).

## Ownership and license

Operated by [Peacekeeper Enterprises, LLC](https://www.peacekeeper.com/) (contact: `mcp@peacekeeper.com`).
See also [Peacekeeper Featured Builds](https://www.peacekeeper.com/featured-builds).

The vendored plugin manifest and configuration files in this directory are licensed under the
MIT License ([`LICENSE`](./LICENSE)); use of the hosted service is governed by the service's
[Terms](https://gridrocket.dev/terms) and [Privacy Policy](https://gridrocket.dev/privacy).

## Updating the submission

Keep this directory in sync with `external_plugins/gridrocket` in `xai-org/plugin-marketplace`.
After edits, run `python3 scripts/generate-plugin-index.py`,
`python3 scripts/validate-catalog.py`, and `python3 scripts/generate-plugin-index.py --check`.
