# DramaPilot for Grok Build

[DramaPilot](https://dramapilot.com/) is an AI short-drama tool that goes from one sentence to a finished episode: outline, scripts, character and scene images, storyboards, and final video. This plugin connects Grok Build to the hosted DramaPilot MCP server.

## Installation

Once accepted into the xAI marketplace, open `/plugin` in Grok Build, search for **DramaPilot**, and install. Then configure the plugin with your own DramaPilot API key. The key is sent as `Authorization: Bearer <your key>`. No API key is bundled in this plugin.

Setup guide: https://dramapilot.com/mcp

## Components and permissions

This plugin contains one HTTP MCP connection. It has no scripts, lifecycle hooks, local executables, or dependency installation.

Each user supplies their own DramaPilot API key. Calls are billed against that user's own DramaPilot credits.

## Network and authentication

- `https://dramapilot.com/api/mcp`: hosted DramaPilot MCP server over Streamable HTTP.
- Authentication: `Authorization: Bearer` header with the user's own DramaPilot API key, declared as the `DRAMAPILOT_API_KEY` plugin variable. The plugin does not read local secrets or environment variables.

## Ownership and license

Maintained by DramaPilot. Contact: support@dramapilot.com. Plugin files are MIT licensed; use of the hosted service is governed by the [DramaPilot terms](https://dramapilot.com/terms-of-service) and [privacy policy](https://dramapilot.com/privacy-policy).













