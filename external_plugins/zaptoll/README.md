# ZapToll plugin for Grok Build

Connect Grok Build to [ZapToll](https://zaptoll.com), a hosted store of live data tools for AI agents
(MCP server `com.zaptoll/mcp`, version 1.6.1). Look up current stock and crypto prices, SEC filings and
company financials, insider trades, economic data, web pages, and US property, flood and fire zone
information, and pay per call.

## Installation

In Grok Build, open `/plugin`, search for **ZapToll**, and install.

## Get a key

Every tool call needs a ZapToll API key.

1. Get a free key: send `POST https://zaptoll.com/v1/keys` with no body, or use "Get my free $1 key"
   on https://zaptoll.com. New keys start with $1 of free credit (1,000 credits). No card is needed.
2. Set the key as the environment variable `ZAPTOLL_API_KEY` before starting Grok Build.

The plugin's `.mcp.json` sends the key as `Authorization: Bearer ${ZAPTOLL_API_KEY}` to
`https://zaptoll.com/mcp`. If your Grok Build version does not fill in that header, add the ZapToll
server as a remote HTTP MCP server with the header `Authorization: Bearer <your key>`.

## What you get

- **MCP server** `zaptoll` at `https://zaptoll.com/mcp` (Streamable HTTP).

The MCP server lists 30 tools, including:

| Area | Tools |
|---|---|
| Markets | `stock_quote`, `crypto_quote`, `market_pulse`, `fx_rate`, `economic_indicator` |
| Companies and SEC | `records_entity`, `company_financials`, `sec_search`, `insider_trades`, `earnings_calendar` |
| Web and documents | `web_search`, `web_read`, `page_read`, `pdf_extract`, `page_screenshot` |
| Property and hazards | `property_lookup`, `flood_zone`, `fire_zone`, `property_risk`, `insurance_estimate`, `area_demographics`, `building_permits`, `zip_housing_trends` |
| Crypto risk | `token_verdict` |
| Account | `wallet_balance` (free) |

The store at https://zaptoll.com/store has 313 tools in total, also reachable over MCP at
https://zaptoll.com/mcp/store.

## Example prompts

- "What is Apple's stock price right now?"
- "Show the latest 10-K and 8-K filings for Microsoft."
- "Check the FEMA flood zone for 350 5th Ave, New York, NY 10118."
- "What is the price of Bitcoin and Solana?"

## Pricing

Pay per call, no subscription and no monthly minimum. Prices are in credits (1 credit = $0.001) and
are listed in each tool description and at https://zaptoll.com/pricing. For example, a stock or
crypto quote costs 3 credits ($0.003). You only pay for good answers: failed or empty results are
free. Market data can be delayed and is not investment advice.

## Network and credentials

- `https://zaptoll.com/mcp`: hosted MCP server (Streamable HTTP). The store MCP endpoint is
  `https://zaptoll.com/mcp/store`.
- `https://zaptoll.com/v1/keys`: creates a free API key.

Credentials: a ZapToll API key, sent only to `https://zaptoll.com` as a Bearer token. The plugin
bundles no key, runs no scripts or hooks, installs nothing, and requests no filesystem or shell
access. It reads `ZAPTOLL_API_KEY` only to fill in the Authorization header for the ZapToll server.

## Ownership and license

Maintained by Northwest Enterprises Inc. Source: https://github.com/agrandrey-sys/zaptoll.
The files in this plugin are MIT licensed (see LICENSE). Use of the ZapToll service is governed by
the [ZapToll terms](https://zaptoll.com/terms) and [privacy policy](https://zaptoll.com/privacy).
