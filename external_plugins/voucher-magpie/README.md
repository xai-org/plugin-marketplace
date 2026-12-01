# Voucher Magpie plugin for Grok Build

Ask Grok Build for a discount code and get live, checked codes and deals from 23,000+ shops in the UK ([Voucher Magpie](https://vouchermagpie.co.uk)), the USA and 40 more countries ([Promo Magpie](https://promomagpie.com)). Every offer comes from the shop itself or its official affiliate programme, with its terms, its end date and when it was last checked. 50% of the commission can go to the charity, club or school you pick, at no cost to you.

## Installation

In Grok Build, open `/plugin`, search for **Voucher Magpie** and install. No sign-in or API key.

## What you get

- **MCP server** `voucher-magpie` at `https://mcp.vouchermagpie.co.uk/mcp` (Streamable HTTP, no token or headers).
- **Skill** `voucher-magpie`: describes the server's tools, parameters (`country`, `charity`, `eligible`) and results.

### Tools

| Tool | What it does |
|---|---|
| `search_offers` | Codes and deals for a product, category or shop, by relevance, ending soonest, newest or most popular |
| `get_store_offers` | One shop's offers, delivery, returns and discount schemes |
| `list_stores` | Shops by category or by saving |
| `list_charities` | Charities, clubs and schools the user can support |
| `choose_charity` | Confirm a cause, what it has raised, and its slug for the links |
| `get_charity` | A cause's details and what it has raised |

All six are read-only.

## Example prompts

- "Find me a working discount code for trainers"
- "What deals are there on Mountain Warehouse?"
- "Any student or key worker discounts on laptops?"
- "I want my shopping to support Cancer Research UK"

## Network endpoints and credentials

- Calls only `https://mcp.vouchermagpie.co.uk/mcp`, the Voucher Magpie MCP server, to search offers and causes.
- Needs no credentials, permissions or local files. No hooks, scripts or local commands.
- The server receives only the parameters of each tool call (search, country, cause), never the conversation. Privacy: https://vouchermagpie.co.uk/privacy#ai-assistants

## About

Voucher Magpie and Promo Magpie are run by Digital Gnome Ltd. The same server is listed as a ChatGPT plugin and a Gemini CLI extension: https://vouchermagpie.co.uk/ai-assistant

## License

MIT. Support: https://vouchermagpie.co.uk/contact · hello@vouchermagpie.co.uk
