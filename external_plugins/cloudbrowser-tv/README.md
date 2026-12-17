# Cloudbrowser.tv for Grok Build

Check which persistent Chrome browsers are running, paused, or busy before starting a QA task. The plugin connects to the existing Cloudbrowser.tv MCP server. It is designed for the Grok Build terminal client.

## Set up

Create a personal API token in your Cloudbrowser.tv workspace with only `browsers:read`. Follow the [API token guide](https://cloudbrowser.tv/docs/api-tokens) and set `CLOUDBROWSER_TV_READ_TOKEN` in the environment launching Grok Build. Restart the client if you set the variable after launching it. Keep the token in your usual secret store and outside the repository, prompts, and logs.

Install the plugin from the Grok Build marketplace. For a first check, ask: “List the running and paused browsers in my Cloudbrowser.tv workspace.” The plugin uses `list_browsers` for status and `cloudbrowser_get_usage` for included time and concurrency. If authentication fails, verify that the token is active, read-scoped, and belongs to the intended workspace.

## Access and network

The package sends the configured Bearer token to `https://cloudbrowser.tv/mcp` over HTTPS. The token's server-enforced scope limits access to the selected workspace. It needs no lifecycle or page-operation scope. The bundled skill uses inventory and usage data and does not issue browser actions. There are no install scripts, hooks, or executables in the package. Revoke the token from the workspace when it is no longer needed.

See the [virtual browser guide](https://cloudbrowser.tv/virtual-browser) for how persistent Chrome workspaces are used.
