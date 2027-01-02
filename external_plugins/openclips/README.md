# OpenClips for Grok Build

Generate launch-ready video ads, images, audio, and multi-model creative assets
with the official [OpenClips MCP connector](https://openclips.ai/mcp).

## Installation

Once accepted into the xAI marketplace, open `/plugin` in Grok Build, search
for **OpenClips**, and install. Complete the host's OAuth 2.1 connection flow
with your OpenClips account. No API key or credentials are bundled in this
plugin.

Try: "Use OpenClips to quote the price and generate a 9:16 product ad video
for this brief using my saved brand kit."

## Components and permissions

This plugin contains one hosted HTTP MCP connection and one workflow skill. It
has no scripts, lifecycle hooks, local executables, or dependency installation.
The connector accesses only workspaces, brand kits, products, characters, and
creatives authorized for the connected OpenClips account. Paid media generation
quotes its exact credit price before confirmation and spends credits according
to the user's account plan or top-up balance (failed renders refund
automatically). The skill grants no permission to run actions the user has not
requested.

## Network and authentication

- `https://mcp.openclips.ai`: hosted Streamable HTTP MCP server and OAuth 2.1
  protected-resource metadata (`/.well-known/oauth-protected-resource`).
- `https://openclips.ai`: OpenClips account sign-in, live pricing
  (`https://openclips.ai/pricing.md`), and creative asset deep links.
- Media upload and download URLs returned by tools: transfer only user-requested
  assets using those operation-specific URLs.

An authenticated OpenClips account is required for generation. The host manages
OAuth tokens; this plugin never reads local secrets, `.env` files, or
environment variables. Companion MIT open-source local skills and CLI live at
[github.com/openclips/skills](https://github.com/openclips/skills).

## Ownership and license

Maintained by OpenClips Inc. ([official GitHub organization](https://github.com/openclips)).
Contact: support@openclips.ai. Plugin files are MIT licensed; use of the hosted
service is governed by [OpenClips Terms](https://openclips.ai/legal/terms) and
[Privacy Policy](https://openclips.ai/legal/privacy).

## Updating the submission

Keep this folder in sync with `external_plugins/openclips` in the xAI
marketplace. After updating vendored files, run
`python3 scripts/generate-plugin-index.py`,
`python3 scripts/validate-catalog.py`, and
`python3 scripts/generate-plugin-index.py --check`, then submit a PR.
