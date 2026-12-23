# Signal Lab plugin for Grok Build

Signal Lab is a growing catalog of free data sources, updated daily, focused on finance, economics and research: market data and FX, central banks and macro, company filings, energy, trade and more. Each entry records what the source offers, whether it needs a key or sign-up, its licence, and the result of a daily reachability check. AI assistants can search it through Signal Lab's free remote MCP server, with no account or API key.

This plugin connects Grok Build to Signal Lab's hosted MCP server and adds a short skill on how to use it well: search the catalog, read an entry's licence and access details, and point the user to the provider's own documentation and terms before they build on a source.

## Installation

In Grok Build, open `/plugin`, search for **Signal Lab**, and install.

No account, sign-in or API key is needed.

## What you get

- **MCP server** `signal-lab` at `https://signal-lab.qdt.ai/api/mcp` (Streamable HTTP, no authentication).
- **Skill** `signal-lab`: when to use the tools, in what order, and how to report licences and key requirements accurately.

### Main tools

| Area | Tools |
|---|---|
| Search the catalog | `search_catalog`, `get_entry`, `compare_entries`, `list_filters`, `get_working_source` |
| Before you build | `get_source_urls`, `get_ingestion_skill`, `export_catalog` |
| What changed | `whats_new`, `get_changes`, `daily_brief` |
| Market reports and web sources | `search_market_reports`, `get_market_report`, `search_web_sources`, `get_web_source` |
| MCP server audits | `find_mcp_servers`, `get_mcp_audit`, `get_trust_score`, `check_stack` |
| Send to Signal Lab | `suggest_source`, `feedback` (the only tools that write anything) |

All other tools are read-only.

## Network endpoints and credentials

- The plugin calls one endpoint: `https://signal-lab.qdt.ai/api/mcp`, operated by Quantum Data Technologies Ltd.
- It needs no credentials and reads no local files, environment variables or tokens. It ships no hooks, scripts or commands.

## Data handling

- Signal Lab records metadata about each MCP call (the tool name, the MCP client's app name and version, an optional self-reported model name, and the time). Signal Lab does not store prompts or IP addresses with this data; its hosting provider keeps standard server logs, as the privacy policy explains.
- `suggest_source` and `feedback` store what you send for review, as described in the privacy policy. They are only called when you ask.
- Privacy policy: <https://signal-lab.qdt.ai/privacy>
- Terms: <https://signal-lab.qdt.ai/terms>

## Limitations

Signal Lab describes data sources; it does not host or resell their data. Free tiers, limits and licences belong to the providers and can change, so check each provider's terms before reuse. Information is presented for educational purposes only.

## Licence and support

- Plugin files: MIT (see `LICENSE`). Catalog data: CC BY 4.0, see [LICENSE-DATA.md](https://github.com/quantumdatatechnologies/signal-lab-catalog/blob/main/LICENSE-DATA.md).
- Source: https://github.com/quantumdatatechnologies/signal-lab-catalog
- Support: signal-lab@qdt.ai or https://signal-lab.qdt.ai/feedback
