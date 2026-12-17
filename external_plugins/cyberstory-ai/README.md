# CyberStory AI for Grok Build

Interactive storytelling integration via the hosted CyberStory AI MCP server. Search stories, draft interactive story scenes, choose art styles, and submit stories for review. Sign in with a CyberStory AI account over OAuth.

- Website: <https://cyberstory.ai>
- Connection & setup guide: <https://cyberstory.ai/connect>

## Installation

Once accepted into the xAI marketplace, open `/plugin` in Grok Build, search for
**CyberStory AI**, and install. Complete the host's OAuth 2.1 connection flow
with your CyberStory AI account. No API key or credentials are bundled in this
plugin.

Try: "Search CyberStory AI stories, inspect my story drafts, and help outline the next interactive scene."

## Components and permissions

This plugin contains a single HTTP MCP configuration (`https://cyberstory.ai/mcp`) and asset/metadata
files. It includes no scripts, lifecycle hooks, local binaries, or dependency installation.

- Read-only / inspection tools include: `search_stories`, `list_my_stories`, `list_my_adventures`.
- Mutating / execution tools include: `create_story_draft`, `submit_story_for_review`.

Read tools query stories and drafts scoped to the authenticated user. Write actions (`create_story_draft`, `submit_story_for_review`) create or submit drafts in the user's CyberStory AI account only when requested.

## Network and authentication

- `https://cyberstory.ai/mcp`: hosted Streamable HTTP MCP endpoint.
- `https://cyberstory.ai/.well-known/oauth-protected-resource`: OAuth 2.0 Protected Resource Metadata (RFC 9728).
- `https://sgsucufgfaprjgifxyhr.supabase.co/auth/v1/.well-known/oauth-authorization-server`: OAuth 2.1 authorization server metadata with Dynamic Client Registration and PKCE (`S256`).
- Terms of Service: <https://cyberstory.ai/terms>
- Privacy Policy: <https://cyberstory.ai/privacy>

An authenticated account on the service is required; OAuth tokens are managed by the MCP host (no credentials or API keys are bundled in this plugin). This submission was statically validated against the marketplace
schema; end-to-end OAuth and tool execution can be tested against `https://cyberstory.ai/mcp`
during review (contact `mcp@peacekeeper.com` if a review test account is needed).

## Ownership and license

Operated by [Peacekeeper Enterprises, LLC](https://www.peacekeeper.com/) (contact: `mcp@peacekeeper.com`).
See also [Peacekeeper Featured Builds](https://www.peacekeeper.com/featured-builds).

The vendored plugin manifest and configuration files in this directory are licensed under the
MIT License ([`LICENSE`](./LICENSE)); use of the hosted service is governed by the service's
[Terms](https://cyberstory.ai/terms) and [Privacy Policy](https://cyberstory.ai/privacy).

## Updating the submission

Keep this directory in sync with `external_plugins/cyberstory-ai` in `xai-org/plugin-marketplace`.
After edits, run `python3 scripts/generate-plugin-index.py`,
`python3 scripts/validate-catalog.py`, and `python3 scripts/generate-plugin-index.py --check`.
