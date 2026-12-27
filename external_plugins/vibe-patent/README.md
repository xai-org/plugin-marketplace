# Vibe Patent for the Grok Build CLI

Turn your code into a U.S. provisional patent application, and request review and filing by a registered patent attorney.

This plugin connects the Grok Build CLI to the Vibe Patent MCP server and adds a `code-to-patent` skill. Your coding agent prepares a software specification from your repository and adds it to your Vibe Patent disclosure.

## Setup

1. Install the plugin: `grok plugin install vibe-patent`.
2. On first use, sign in to Vibe Patent in the browser and approve access. You need a free Vibe Patent account.

## First prompt

Open your project and ask the agent:

> Prepare a patent disclosure from this repo with Vibe Patent.

## Network access and permissions

- **Network endpoints:**
  - `https://api.vibepatent.ai/functions/v1/api-v1-mcp-server`: the Vibe Patent MCP server, for disclosure intake, analysis, specification drafting, and patent application filing requests.
  - `https://api.vibepatent.ai/storage/`: file uploads through short-lived signed links issued by the MCP server.
  - `https://oauth.vibepatent.ai`: OAuth sign-in and consent.
- **Credentials:** OAuth sign-in in the browser with a free Vibe Patent account. The plugin requires no API key or environment variable.
- **Components:** one MCP server connection and one skill. The plugin includes no hooks, scripts or binaries.

## Documentation

https://vibepatent.ai/docs

## About

Vibe Patent is a service of Patrick IP Law, 134 N 4th St, Brooklyn, NY 11249. Responsible attorney: Christopher R. Patrick, Esq.

Support: support@vibepatent.ai

## License

Apache License 2.0. See [LICENSE](LICENSE) and [NOTICE](NOTICE).
