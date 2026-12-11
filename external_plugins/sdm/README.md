# SDM (Social Digital Marketer) for Grok Build

SDM is an AI social media manager for agents: draft, review, schedule and publish social posts across your channels,
and read how they did. Nothing is published without your approval. Source and docs:
[github.com/sdmhq/sdm](https://github.com/sdmhq/sdm).

## Installation

Once accepted into the xAI marketplace, open `/plugin` in Grok Build, search for **SDM**, and install. Grok Build opens
SDM's sign-in page the first time the MCP server is used; you choose the workspace and what the plugin may do. No API
key or credentials are bundled in this plugin.

Try: "Use SDM to turn https://example.com/blog/launch into a LinkedIn and an X post and send them for review."

## Components and permissions

This plugin contains one HTTP MCP connection and one skill (`skills/sdm/SKILL.md`, the same skill published in
[sdmhq/sdm](https://github.com/sdmhq/sdm/tree/main/skills/sdm)). It has no scripts, lifecycle hooks, local executables
or dependency installation.

- Publishing needs a person's approval: the server refuses to publish an item nobody approved, and the tools that
  approve or publish only run after the user confirms that exact action in the conversation (`confirmed_by_user`).
- Some actions (generating posts or media) use SDM credits under the account's plan.

## Network and authentication

- `https://app.socialdigitalmarketer.com/mcp`: hosted MCP server (streamable HTTP).
- OAuth 2.1 endpoints advertised by `https://app.socialdigitalmarketer.com/.well-known/oauth-authorization-server`:
  dynamic client registration, authorization (PKCE) and token exchange, handled by the MCP host.
- `https://app.socialdigitalmarketer.com`: SDM account sign-in and links to posts in the app.

The host manages OAuth tokens; the plugin does not read local secrets or environment variables.

## Ownership and license

Maintained by Phronesis AI Lab, the company behind SDM ([sdmhq](https://github.com/sdmhq) on GitHub;
https://socialdigitalmarketer.com; hello@socialdigitalmarketer.com). MIT licensed; see `LICENSE`.
