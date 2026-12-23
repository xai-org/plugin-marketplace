# CarteaMare plugin for Grok Build

Connect Grok Build to [CarteaMare](https://carteamare.ro/en/api), a free API with public data on every firm in the Romanian trade register (about 2.6 million, 1.5 million active), from ONRC, the Ministry of Finance and ANAF.

Ask things like "is firm 5022670 registered for VAT?", "show Dedeman revenue 2020 to 2025", "new companies registered in Cluj this month".

## Installation

In Grok Build, open `/plugin`, search for **CarteaMare**, and install. No sign-in and no API key are needed to start.

## What you get

- **MCP server** `carteamare` at `https://carteamare.ro/mcp` (Streamable HTTP, read only). Tools: `search_companies`, `get_company`, `get_financials`, `check_vat_invoice`, `new_companies`, `validate_cui`, and a watchlist (`watchlist_add`, `watchlist_list`, `watchlist_remove`, `watchlist_changes`) that needs a free key.
- **Skill** `carteamare`: how to use the tools well (search by name first, quote the source and date, null means not filed, call out radiated or insolvent firms) plus a curl fallback for the REST API.

## Limits and key

Without a key: 50 calls a day per IP address. A free key (email only, 10,000 calls a month) from https://carteamare.ro/en/api/key can be sent in an `X-API-Key` header if you add it to the MCP configuration.

## Security

- Network endpoints called: `https://carteamare.ro/mcp` and `https://carteamare.ro/api/v1` only.
- Credentials: none required. Optional free API key.
- No hooks, no scripts, no telemetry, no environment variables read. Markdown skill and one MCP config.
- Source and docs: https://github.com/chddaniel/carteamare-api . Operator: CHGROUP - FZCO. License MIT.
