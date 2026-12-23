# CarteaMare endpoints (checked live 2026-12-16)

REST base: https://carteamare.ro/api/v1 (header `X-API-Key` or `Authorization: Bearer`, optional)

| Endpoint | Use |
|---|---|
| GET /search?q=&county=&status=active&limit= | Find firms by name, CUI or trade register number (J...) |
| GET /companies/{cui} | Profile: identity, status, address, CAEN, ANAF tax status, debts, risk, latest financials, public money |
| GET /companies/{cui}/financials | All annual statements 2008 to 2025 |
| GET /companies/new?days=&county=&caen=&limit= | Newly registered firms |
| GET /validate/{cui} | Check digit of a CUI, free, not counted |
| GET /usage | This month's usage for your key |
| GET/POST /watchlist, DELETE /watchlist/{cui}, GET /watchlist/events | Watch up to 1000 firms and read changes (VAT, e-Factura, inactive, radiation, debts). Needs a key |
| POST /keys | Request a free key by email |

MCP: https://carteamare.ro/mcp (streamable HTTP, protocol 2025-03-26). OAuth address for connector UIs: https://carteamare.ro/mcp/oauth (sign in with the emailed free key). For apps that cannot send headers: `https://carteamare.ro/mcp?key=YOUR_KEY`.

Limits: no key 50 calls a day and 10 a minute per IP; free key 10,000 a month and 60 a minute; hard cap per IP 120 a minute and 5,000 a day. Over a limit: HTTP 429 with Retry-After.

Contact: contact@carteamare.ro. Operator: CHGROUP - FZCO.
