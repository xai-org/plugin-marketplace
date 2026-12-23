# SalesQL plugin for Grok Build

Connect Grok Build to [SalesQL](https://salesql.com), the B2B contact data platform.
Find leads, reveal their emails (with verification status) and phone numbers, check
whether addresses accept mail, and enrich people and companies, all from your
conversation, through the hosted SalesQL MCP server.

## Installation

In Grok Build, open `/plugin`, search for **SalesQL**, and install.

On first connection, Grok opens the SalesQL sign-in in your browser. Sign in with your
SalesQL account and approve the connection. No API key is needed and nothing should be
pasted into chat. The MCP server works on every SalesQL plan, including Free.

## What you get

- **MCP server** `salesql` at `https://mcp.salesql.com/mcp` (Streamable HTTP, OAuth 2.1).
- **Skill** `find-leads`: end-to-end prospecting. It drafts an ideal customer profile
  from a business description or URL, resolves the search filters, finds matching
  people, shows a shortlist, and reveals contact details only for the leads you approve.
  It contains instructions only: it runs no code, fetches nothing on its own and stores
  nothing.
- No local commands, hooks, scripts or API keys.

### Tools

| Tool | What it does | Credits |
| --- | --- | --- |
| `lookup` | Resolves valid filter values (industry, country, region, company size, company type) | Free |
| `search_people` | Finds professionals by title, company, industry, location and more. Contact data comes back masked. | Free |
| `search_organizations` | Finds companies by name, industry, location, size, type and founding year | Free |
| `enrich_person` | Reveals one person's professional profile, emails and phone numbers | Up to 1 enrichment credit |
| `enrich_person_bulk` | Reveals up to 100 people in one request | Up to 1 enrichment credit per person found |
| `enrich_organization` | Gets one company's firmographic profile | Free |
| `enrich_organization_bulk` | Enriches up to 100 companies in one request | Free |
| `verify_email` | Checks whether one email address accepts mail | 1 verification credit |
| `verify_emails_bulk` | Starts a bulk verification job for up to 500 addresses | 1 verification credit per unique address |
| `get_email_verification_job` | Reads the progress and results of a bulk verification job | Free |
| `get_account_status` | Shows the connected account's plan, credits and limits | Free |

Search and lookup tools are read-only. Only the person enrichment and email verification
tools use credits, and the `find-leads` skill asks before spending them.

## Example prompts

- "Help me find leads for my business: we sell an AI code-review tool for mid-size software companies in Spain."
- "Find 20 heads of sales at SaaS companies in Spain with 51-200 employees."
- "Reveal the work email and phone number for this LinkedIn profile: <url>"
- "What can you tell me about stripe.com? Company size, type, founding year and LinkedIn page."
- "Before I send this campaign, check which of these email addresses accept mail: <addresses>"

## Authentication and network

The plugin connects only to SalesQL hosts. Authentication is OAuth 2.1 authorization code
with PKCE and dynamic client registration; Grok handles the flow.

Network endpoints:

- `https://mcp.salesql.com/mcp`: hosted MCP (Streamable HTTP)
- `https://mcp.salesql.com/authorize`, `/token`, `/register`: OAuth 2.1 + DCR
- `https://mcp.salesql.com/.well-known/oauth-authorization-server`, `/.well-known/oauth-protected-resource/mcp`: discovery metadata
- `https://api.salesql.com/o/authorize/`: SalesQL consent screen during authorization
- `https://app.salesql.com/accounts/login`: human sign-in during authorization

Credentials: a SalesQL account. The consent screen lets the user approve account, search,
email reveal, phone reveal and email verification permissions; phone numbers are only
returned when the phone permission is approved.

## Privacy

SalesQL is for B2B professional use only. Don't use it to locate private individuals or to
get anyone's contact details for personal, non-business purposes. Read the
[privacy policy](https://salesql.com/legal/privacy). People can opt out of SalesQL's
database at the [privacy center](https://salesql.com/privacy-center).

## Resources

- [SalesQL MCP docs](https://salesql.com/docs/mcp): connection guides, prompt library, tools and troubleshooting
- [SalesQL help center](https://salesql.com/help)
- Source of the skill and MCP config: [SalesQL/claude-plugin](https://github.com/SalesQL/claude-plugin)

## License

[MIT](LICENSE)
