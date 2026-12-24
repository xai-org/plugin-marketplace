# Check My COI for Grok Build

Connect Grok Build to [Check My COI](https://checkmycoi.com), a free vendor
certificate of insurance (COI) tracker. Check My COI is a COI document collector
and relay. It does not provide coverage advice, policy-sufficiency opinions, or
work-clearance judgments, and it does not collect tax forms or tax ID numbers.

Hiring companies, property managers, and general contractors use it to keep vendor and subcontractor certificates of insurance organized and to see which ones expire soon.

## Installation

Once accepted into the xAI marketplace, open `/plugin` in Grok Build, search
for **Check My COI**, and install. You can also add the remote MCP server
directly at `https://checkmycoi.com/mcp`.

Public brochure tools (service, pricing, how to start, terms, support) work
without signing in. When Grok asks to list vendors, read certificates, add a
vendor, or request a research report, complete the OAuth sign-in with your
Check My COI hiring company account and approve access. No API key is needed
and nothing should be pasted into chat.

Setup notes: https://checkmycoi.com/mcp-docs

## Components and permissions

This plugin contains one HTTP MCP connection. It has no scripts, lifecycle
hooks, skills, local executables, or dependency installation.

### Tools

| Tool | Access | What it does |
|---|---|---|
| `get_service`, `get_pricing`, `get_hiring_company_start`, `get_vendor_start`, `get_terms`, `get_support` | Public | Brochure information about Check My COI |
| `start_org_onboarding` | Public | Returns the public link and steps to create a hiring company account |
| `list_vendors` | OAuth `vendors:read` | Lists vendors tracked by the signed-in organization |
| `check_expiration` | OAuth `coi:read` | Returns document dates, days remaining, and missing-document status (document-date tracking only) |
| `read_coi` | OAuth `coi:read` | Returns factual fields from a stored vendor COI |
| `add_vendor` | OAuth `vendors:write` | Adds a vendor to the signed-in organization's tracker |
| `request_research_report` | OAuth `reports:request` | Paid action; shows vendor, plan, price, and renewal terms and requires confirmation before an order is created |

Every tool declares MCP annotations (`readOnlyHint`, `destructiveHint`,
`idempotentHint`, `openWorldHint`).

## Example prompts

- "How much does Check My COI cost for a hiring company?"
- "List all my tracked vendors in Check My COI."
- "Which vendor COIs expire in the next 30 days?"
- "Show me the policy dates and carrier on Acme Electrical's latest COI."
- "Add Apex Roofing to our COI tracker."

## Network and authentication

The plugin connects only to `https://checkmycoi.com`. Authentication is OAuth
2.1 authorization code with PKCE (S256) and dynamic client registration; Grok
handles the flow.

Network endpoints:

- `https://checkmycoi.com/mcp`: hosted MCP (Streamable HTTP)
- `https://checkmycoi.com/oauth/authorize`, `/oauth/token`, `/oauth/register`, `/oauth/revoke`: OAuth 2.1 + DCR
- `https://checkmycoi.com/.well-known/oauth-authorization-server`, `/.well-known/oauth-protected-resource`: discovery metadata

Credentials: a Check My COI hiring company account. The host manages OAuth
tokens; the plugin does not read local secrets or environment variables.
Account data is scoped to the signed-in organization.

## Ownership and license

Maintained by Seven Seas Capital LLC, owner of the Check My COI brand.
Support: https://checkmycoi.com/contact. Plugin files are MIT licensed (see
`LICENSE`); use of the hosted service is governed by the
[Terms](https://checkmycoi.com/terms) and [Privacy Policy](https://checkmycoi.com/privacy).
