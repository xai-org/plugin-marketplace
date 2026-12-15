# GridRocket Relay for Grok Build

Remote Delphi and Free Pascal build relay via the hosted GridRocket Relay MCP server. Inspect connected relays and compiler info, upload build archives, trigger compiles on your paired Windows relay connector, and track or cancel jobs.

- Website: <https://gridrocket.dev/relay>
- Connection & setup guide: <https://gridrocket.dev/relay>
- Additional docs: <https://gridrocket.dev/docs/relay-connector>

## Installation

Once accepted into the xAI marketplace, open `/plugin` in Grok Build, search for
**GridRocket Relay**, and install. Complete the host's OAuth 2.1 connection flow
with your GridRocket Relay account. No API key or credentials are bundled in this
plugin.

Try: "List my connected GridRocket Relay machines, inspect compiler info, and upload a project archive to run a Delphi or Free Pascal build."

## Components and permissions

This plugin contains a single HTTP MCP configuration (`https://gridrocket.dev/mcp/relay`) and asset/metadata
files. It includes no scripts, lifecycle hooks, local binaries, or dependency installation.

- Read-only / inspection tools include: `list_relays`, `compiler_info`, `get_job`.
- Mutating / execution tools include: `create_upload`, `compile`, `cancel_job`.

The plugin connects to GridRocket's hosted relay MCP endpoint and supports OAuth 2.1 DCR/PKCE (or an optional account Bearer tool token configured in the host). Actual compilation executes only when the user pairs their own local Windows relay connector (`https://gridrocket.dev/docs/relay-connector`).

## Network and authentication

- `https://gridrocket.dev/mcp/relay`: hosted Streamable HTTP MCP endpoint.
- `https://gridrocket.dev/.well-known/oauth-protected-resource/mcp/relay`: OAuth 2.0 Protected Resource Metadata (RFC 9728).
- `https://ytlusyqxrcdpheegtypn.supabase.co/auth/v1/.well-known/oauth-authorization-server`: OAuth 2.1 authorization server metadata with Dynamic Client Registration and PKCE (`S256`).
- Terms of Service: <https://gridrocket.dev/terms>
- Privacy Policy: <https://gridrocket.dev/privacy>

An authenticated GridRocket account is required via OAuth 2.1 DCR/PKCE (or a user-supplied Bearer tool token in the MCP host); no credentials or API keys are bundled in this plugin. This submission was statically validated against the marketplace
schema; end-to-end OAuth and tool execution can be tested against `https://gridrocket.dev/mcp/relay`
during review (contact `mcp@peacekeeper.com` if a review test account is needed).

## Ownership and license

Operated by [Peacekeeper Enterprises, LLC](https://www.peacekeeper.com/) (contact: `mcp@peacekeeper.com`).
See also [Peacekeeper Featured Builds](https://www.peacekeeper.com/featured-builds).

The vendored plugin manifest and configuration files in this directory are licensed under the
MIT License ([`LICENSE`](./LICENSE)); use of the hosted service is governed by the service's
[Terms](https://gridrocket.dev/terms) and [Privacy Policy](https://gridrocket.dev/privacy).

## Updating the submission

Keep this directory in sync with `external_plugins/gridrocket-relay` in `xai-org/plugin-marketplace`.
After edits, run `python3 scripts/generate-plugin-index.py`,
`python3 scripts/validate-catalog.py`, and `python3 scripts/generate-plugin-index.py --check`.
