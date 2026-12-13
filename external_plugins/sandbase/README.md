# SandBase for Grok Build

Find AI models and data APIs, inspect their inputs and prices, and run selected tools with your SandBase account.

## Connect your account

Create a dedicated API key with a spending limit in the [SandBase console](https://www.sandbase.ai/console/keys). The plugin connects to the remote MCP server `https://api.sandbase.ai/v1/mcp` and sends `Authorization: Bearer ${SANDBASE_API_KEY}`.

The plugin sends MCP requests and their arguments directly to SandBase over HTTPS. To disconnect, disable the plugin and revoke its dedicated key in the SandBase console.

[SandBase tools and billing documentation](https://github.com/sandbaseai/cli) · [Support](https://github.com/sandbaseai/cli/issues)
