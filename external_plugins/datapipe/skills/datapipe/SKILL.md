---
name: datapipe
description: >-
  Work with business data through the Datapipe MCP server: list the data sources in a
  Datapipe project (Google Analytics, Search Console, ad accounts, CRMs, stores, email,
  finance and project tools), run live queries, combine up to six sources in one
  read-only SQL query, read saved history, check figures, build Report Studio reports and
  make the changes the workspace allows. Use whenever "Datapipe", trydatapipe.com, or the
  user's connected marketing, sales, ecommerce or analytics numbers come up.
---

# Datapipe

Datapipe connects a workspace's data sources (one Analytics property, ad account, store,
CRM or site per data source) inside projects, usually one per client, brand or team. The
`datapipe` MCP server bundled with this plugin acts as the signed-in Datapipe user and only
sees the projects they chose when connecting.

## Before you act

1. **Pick the project first.** When the connection covers several projects, call
   `list_projects` and pass the project name or ID as `project` on every other tool.
2. **Discover, don't guess.** Call `list_sources` to see connected data sources and their
   status, then `list_fields` for a source's datasets and field IDs before `query_data`.
   Never invent field IDs, account IDs or record IDs.
3. **Use exact date ranges.** `query_data` takes an inclusive start and end date. State the
   range you used when you report numbers.
4. **Total counts, weight rates.** When summing or averaging rows, add up counts (clicks,
   sessions, spend, orders) and recompute rates (CTR, conversion rate, ROAS) from their
   totals instead of averaging the row rates.
5. **Changes need permission.** Changes in a data source are off until an owner, admin or
   project manager allows them. Call `list_change_actions` to see what this person may
   change, and confirm with the user before `propose_change`. Every change is recorded and
   can be reversed with `undo_change`.

## Choosing a tool

| You want to | Use |
|---|---|
| See projects and data sources | `list_projects`, `list_sources` |
| Find datasets, fields and metrics | `list_fields`, `list_metrics` |
| Read live numbers | `query_data` |
| Join two to six sources | `combine_data` (one read-only SQLite `SELECT` across the reads) |
| Read stored rows for past dates | `read_saved_history` |
| Double-check figures before sharing them | `check_figures` |
| See what needs attention | `list_alerts` |
| Build or edit a report in Datapipe | `report_studio_design` |
| Run a source's own tools (schema checks, content scores, audits) | `list_source_tools`, `run_source_tool` |
| Make, review or undo a change | `list_change_actions`, `propose_change`, `list_change_requests`, `undo_change` |
| Plan several changes for approval | `prepare_change_plan`, `get_change_plan` |
| Connect a missing data source | `add_data_source` (returns a link the user opens to sign in to that service) |

## When something is missing

- A data source marked as needing reconnection: tell the user to sign in to it again in
  Datapipe; don't retry the read in a loop.
- A data source the project doesn't have yet: call `add_data_source` and give the user the
  link. Nothing connects until they sign in themselves.

Setup guide: https://trydatapipe.com/docs?guide=ai-and-mcp
