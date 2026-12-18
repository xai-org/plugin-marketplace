# Parallel Search

This Grok Build terminal plugin connects to the [Parallel MCP server](https://docs.parallel.ai/integrations/mcp/quickstart) for web search and page fetching.

Add the xAI Official marketplace if needed, then install the plugin and check its tools.

```sh
grok plugin marketplace add https://github.com/xai-org/plugin-marketplace.git
grok plugin install parallel-search --trust
grok mcp list-tools parallel-search
```

The tool list should contain `web_search` and `web_fetch`.

Search queries and URLs you ask to fetch are sent to `https://mcp.parallel.ai/mcp?tools=web_search,web_fetch`. The connection is anonymous and subject to rate limits. It requires no Parallel account, API key, or local executable. Parallel's [Customer Terms](https://parallel.ai/customer-terms) and [Privacy Policy](https://parallel.ai/privacy-policy) apply to the hosted service.

The configuration is adapted from the [MIT-licensed Parallel Search MCP package](https://github.com/parallel-web/search-mcp/blob/ac8e207b9fb1d5febb95d95b90c3a107ebdbdcbc/.mcp.json) and uses Parallel's documented endpoint for new installs. See [LICENSE](LICENSE).
