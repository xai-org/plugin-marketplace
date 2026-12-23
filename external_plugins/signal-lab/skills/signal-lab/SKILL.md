---
name: signal-lab
description: Find free finance, economics and research data sources with Signal Lab. Use when the user needs a free API or dataset (market data, FX, macro, central banks, company filings, energy, trade) and wants to know its licence, whether it needs a key, and whether it is currently reachable.
---

# Signal Lab

The `signal-lab` MCP server (https://signal-lab.qdt.ai/api/mcp) searches Signal Lab, a growing catalog of free data sources, updated daily. Each entry lists what the source offers, its access method, limits, licence and the date it was last checked.

## How to use it

1. Start with `search_catalog`, using plain words such as "daily EUR/USD exchange rates" or "US Treasury yield curve". When the user needs a source that is working right now, use `get_working_source`.
2. Open the best matches with `get_entry` to read access, limits, authentication and licence. Use `compare_entries` to put up to five entries side by side.
3. Before the user builds on a source, call `get_source_urls` to give them the provider's own documentation and terms pages, and `get_ingestion_skill` for the exact request and response format.
4. For recent additions, use `whats_new` or `get_changes`.

## Guidelines

- Report each source's licence and key requirement as the catalog states them, and tell the user to check the provider's current terms before reuse. Free tiers, limits and licences belong to the providers and can change.
- Signal Lab lists sources; it does not proxy or resell their data. Fetch data directly from the provider.
- `suggest_source` and `feedback` send what you write to Signal Lab's private review queue. Only call them when the user asks you to, and leave out personal information.
