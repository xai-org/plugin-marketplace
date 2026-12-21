# Datapipe plugin for Grok Build

Connect Grok Build to [Datapipe](https://trydatapipe.com) and work with the data sources in
your Datapipe projects: Google Analytics, Search Console, ad accounts, CRMs, stores, email,
finance and project tools.

## Installation

In Grok Build, open `/plugin`, search for **Datapipe**, and install.

On first connection, Grok opens the Datapipe sign-in in your browser. Sign in and choose the
projects Grok may use. No API key is needed and nothing should be pasted into chat. A free
Datapipe plan includes 3 data sources.

## What you get

- **MCP server** `datapipe` at `https://trydatapipe.com/mcp` (Streamable HTTP, OAuth 2.1 with
  dynamic client registration).
- **Skill** `datapipe`: how to use the Datapipe tools well (pick the project, discover fields
  before querying, total counts and recompute rates, confirm changes before making them).

### Tools

| Area | Tools |
|---|---|
| Projects and sources | `list_projects`, `list_sources`, `list_fields`, `list_metrics`, `add_data_source`, `set_up_custom_api` |
| Reading data | `query_data`, `combine_data`, `read_saved_history`, `check_figures`, `list_alerts`, `list_published_data`, `read_published_data` |
| Source tools | `list_source_tools`, `run_source_tool` |
| Reports | `report_studio_design` |
| Changes | `list_change_actions`, `propose_change`, `undo_change`, `list_change_requests`, `prepare_change_plan`, `get_change_plan`, `list_permissions`, `turn_off_changes`, `request_changes_on` |
| Team access | `list_team`, `reduce_team_access`, `request_team_access` |

Changes in a data source stay off until a workspace owner, admin or project manager allows
them, and every change is recorded with its before and after values.

## Links

- Setup guide: https://trydatapipe.com/docs?guide=ai-and-mcp
- Security: https://trydatapipe.com/security
- Support: info@trydatapipe.com
