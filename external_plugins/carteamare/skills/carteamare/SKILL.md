---
name: carteamare
description: Look up any Romanian company by name or CUI. Returns trade register identity, ANAF VAT and e-Factura status, tax debts, annual financial statements 2008 to 2025, a 0 to 100 risk score, public money received, and newly registered firms. Free, official public sources. Use when the user asks about a Romanian firm, a CUI, whether a firm is VAT registered, whether you can invoice it with VAT, its revenue or profit, or its risk.
version: 1.0.0
homepage: https://carteamare.ro/en/api
metadata:
  openclaw:
    homepage: https://carteamare.ro/en/api
    requires:
      bins:
        - curl
    envVars:
      - name: CARTEAMARE_API_KEY
        required: false
        description: Optional free CarteaMare API key (10,000 calls a month). Without it the API allows 50 calls a day per IP address. Get one with an email address at https://carteamare.ro/en/api/key
---

# CarteaMare: Romanian company data

Free public data on every firm in the Romanian trade register (about 2.6 million, 1.5 million active), from ONRC (trade register), the Ministry of Finance and ANAF (tax authority). Read only. No account, no card.

Base URL: `https://carteamare.ro/api/v1`
Docs: https://carteamare.ro/en/api (OpenAPI 3.1 at https://carteamare.ro/api/v1/openapi.json)

## When to use

- The user gives a Romanian company name or a CUI (tax ID, with or without the "RO" prefix) and wants facts about it.
- "Is firm X registered for VAT?", "Can I invoice X with VAT?", "Is X in the e-Factura register?", "Is X an inactive taxpayer?"
- Revenue, profit, employees or balance sheet figures for a Romanian firm, any year 2008 to 2025.
- A quick risk check before a contract or credit: tax debts, inactive status, insolvency, risk score with reasons.
- Newly registered Romanian companies by county or CAEN code (lead lists).

Do not use it for firms outside Romania, or for information about private individuals.

## Workflow

1. If you only have a name, search first to get the CUI:
   `curl -s "https://carteamare.ro/api/v1/search?q=dedeman&limit=5"`
   Pick the right match by name, county and status. Show the user the candidates if more than one is plausible.
2. Validate a CUI offline-cheap (does not count toward limits):
   `curl -s https://carteamare.ro/api/v1/validate/5022670`
3. Get the company profile:
   `curl -s https://carteamare.ro/api/v1/companies/5022670`
4. Get all annual statements:
   `curl -s https://carteamare.ro/api/v1/companies/5022670/financials`
5. Newly registered firms:
   `curl -s "https://carteamare.ro/api/v1/companies/new?days=30&county=Cluj&limit=20"`

With a key, add the header: `-H "X-API-Key: $CARTEAMARE_API_KEY"`. Only send the key if the user has set the variable. Never print it.

## Reading the answer

- Everything is under `data`. Every block has a `source` object with the official source name, link and date. Quote the source date when you state ANAF facts.
- `data.tax`: `vat.active` and `vat.since`, `vat_on_cash` (TVA la incasare), `e_invoice` (RO e-Factura register), `anaf_inactive`. `data.tax.freshness` says `live`, `cache` or `periodic_import`: say how fresh the ANAF check is.
- `data.debts`: ANAF list of firms with overdue tax obligations (`on_list`, `total` in lei).
- `data.risk`: `score` 0 to 100 (higher is riskier), `level`, `reasons` (a list; explain them in plain words).
- `data.latest_financials`: the latest filed year. Amounts are whole lei (RON). Some fields can be null (small firms and banks file different templates); say "not filed" instead of guessing.
- `data.public_money`: public contracts (SICAP), EU funds and state aid, when any.
- Amounts: convert to EUR only if the user asks, and say which rate you used.

## Rules

- Present facts with their source and date. Do not infer more than the data says. A missing field means the data is not available, not that the value is zero.
- A firm with `status.code` other than `activa` (radiated, in insolvency, in liquidation) must be called out first.
- Rate limits: without a key 50 calls a day per IP and 10 a minute; with a free key 10,000 a month and 60 a minute. On HTTP 429 wait for the `Retry-After` header seconds, or tell the user to get a free key at https://carteamare.ro/en/api/key.
- This is public registry data, not legal, tax or credit advice. For a decision that matters, tell the user to confirm at ANAF or the trade register.

## MCP alternative

The same data is available as an MCP server (10 tools) at `https://carteamare.ro/mcp`, keyless for testing, optional `X-API-Key` header. Tools: `search_companies`, `get_company`, `get_financials`, `check_vat_invoice`, `new_companies`, `validate_cui`, plus a watchlist (`watchlist_add`, `watchlist_list`, `watchlist_remove`, `watchlist_changes`) that needs a free key. See `references/endpoints.md`.
