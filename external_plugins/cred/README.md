# CRED Data plugin for Grok Build

Connect Grok Build to [CRED](https://www.credplatform.com), B2B company and people data.
Search and filter companies and people by industry, size, revenue, funding, location,
technology stack, web traffic, marketing and sponsorship spend; read a company's profile,
headline metrics, relationships and brand engagement; see your workspace's CRM records and
saved reports; and add what you find to your CRED lists. Every call is scoped to your own
CRED workspace.

## Installation

In Grok Build, open `/plugin`, search for **CRED**, and install.

On first connection, Grok opens the CRED sign-in in your browser. Sign in with your CRED
account, or create a free one from the sign-in page. No API key is needed and nothing
should be pasted into chat.

## What you get

- **MCP server** `cred` at `https://mcp.credplatform.com/servers/dead6584b96445209b1f1b444a8b642b/mcp`
  (Streamable HTTP, OAuth 2.0 with PKCE and dynamic client registration).
- **33 tools**, listed without sign-in in the public server card at
  `https://mcp.credplatform.com/.well-known/mcp/server-card.json`. 31 are read-only and 2
  write (`add_company_to_list`, `add_person_to_list`); every tool carries MCP annotations.

| Area | Tools |
|---|---|
| Search | `search_companies`, `search_persons` |
| Companies | `company_overview`, `company_metrics_snapshot`, `get_company_latest_metric`, `entity_relationship_graph`, `account_engagement_summary` |
| Brand engagement | `company_employee_brand_interactions`, `get_brand_interactions_summary`, `get_brand_interaction_details`, `get_companies_brand_interactions_scrape_jobs`, `calculate_brand_interaction_credit_cost_estimation` |
| CRM records | `account_by_company_id`, `contact_by_person_id`, `opportunity_value_by_stage` |
| Lists | `find_lists`, `get_list_contents`, `add_company_to_list`, `add_person_to_list` |
| Reports | `reports_connection`, `report_by_id`, `report_types` |
| Custom fields | `find_custom_fields`, `get_custom_field_values`, `preview_bulk_enrichment_cost` |
| Lookups | `find_categories`, `find_departments`, `find_interests`, `find_news_topics`, `find_products`, `find_regions`, `find_sports`, `find_data_descriptions` |

## Example prompts

- "Give me a company brief on Nike."
- "Build me a list of up to 25 US beverage brands with over $50M revenue."
- "Which sportswear companies have the highest sponsorship spend this year?"
- "Show the headline metrics and web traffic trend for Red Bull."
- "Find heads of partnerships at US fintech companies with 200 to 1,000 employees."

## Authentication and network

The plugin connects only to CRED hosts. Authentication is OAuth 2.0 authorization code
with PKCE and dynamic client registration; Grok handles the flow.

Network endpoints:

- `https://mcp.credplatform.com/servers/dead6584b96445209b1f1b444a8b642b/mcp`: hosted MCP (Streamable HTTP)
- `https://mcp.credplatform.com/.well-known/oauth-protected-resource`: protected-resource metadata
- `https://auth.credplatform.com`: OAuth 2.0 authorization server (authorize, token, register)
- `https://commercial.credplatform.com`: human sign-in and sign-up during authorization

Credentials: a CRED account. The token is sent as `Authorization: Bearer` on the MCP
endpoint. The plugin stores no API key and requests no filesystem or shell access, and it
ships no hooks, skills or scripts. Tools act only on data the signed-in user's CRED
workspace can already see. Tools that spend CRED credits have a free cost-estimate tool
beside them.

## Support

- Docs: https://www.credplatform.com/connectors/mcp
- Support: api-support@credplatform.com
- Privacy policy: https://www.credplatform.com/privacy-policy
- Terms: https://www.credplatform.com/terms

## License

MIT for the files in this plugin. Use of the hosted MCP server is governed by the
[CRED terms](https://www.credplatform.com/terms) and
[privacy policy](https://www.credplatform.com/privacy-policy).
