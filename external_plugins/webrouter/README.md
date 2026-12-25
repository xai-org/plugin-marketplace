# WebRouter

[WebRouter](https://github.com/Nimbleway/webrouter) puts one interface in front of many web
search, extraction and browser backends. This plugin gives Grok Build the WebRouter MCP server,
so it can search the web and read pages. Search and page extraction work with no API key; any
provider key you add unlocks more backends and fallbacks.

Full documentation: [docs.webrouter.net](https://docs.webrouter.net/) (MCP server guide:
[docs.webrouter.net/mcp-server](https://docs.webrouter.net/mcp-server)).

## What it ships

One stdio MCP server, `webrouter`, started locally with
`uvx --python ">=3.11" --from "webrouter[mcp]==0.18.0" web-router-mcp` (the
[`webrouter`](https://pypi.org/project/webrouter/) package on PyPI, pinned to 0.18.0). It needs
[uv](https://docs.astral.sh/uv/). No skills, hooks, commands, agents or LSP servers.

Tools served by default: `search`, `extract`, `fetch_raw`, `web_run`, `budget_start` and
`budget_status`. The `web-router://capabilities` resource lists the backends available on the
machine and which variable would add each missing one.

## Credentials

None required. With no key, `search` and `extract` use backends that need no account.

Optional provider keys (for example `EXA_API_KEY`, `TAVILY_API_KEY`, `FIRECRAWL_API_KEY`) are read
from the server's environment, or from `.env` in WebRouter's user config folder. A key that is set
is used, and that provider bills its owner. The plugin's `.mcp.json` sets
`WEB_ROUTER_MCP_CWD_ENV=off` and `WEB_ROUTER_MCP_REMEMBERED_ENV=off`, so the server does not read
the `.env` of the project Grok Build runs in, nor a `.env` path remembered from an earlier session.
Only provider credential variables are read from any file, and their values are never returned or
logged. The full list of variables is in
[`.env.example`](https://github.com/Nimbleway/webrouter/blob/v0.18.0/.env.example).

## Network endpoints

- PyPI and its file host, once, when `uvx` installs the package.
- The search or extraction backend chosen for each call. With no key, WebRouter tries the
  anonymous tiers of Nimble, Tavily, You.com, Exa, Parallel and Keenable for search, and Nimble,
  Tavily, Jina Reader, Firecrawl and Keenable for page text, in that order, moving on when one is
  rate-limited. With keys, the providers you configured come first.
- The pages you ask it to read.

## License

Apache-2.0, like [WebRouter](https://github.com/Nimbleway/webrouter/blob/v0.18.0/LICENSE).
