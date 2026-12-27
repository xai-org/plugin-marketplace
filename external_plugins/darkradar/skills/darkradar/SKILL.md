---
name: darkradar
description: >-
  Work with Dark Radar threat intelligence through the Dark Radar MCP server: infostealer
  malware families, threat actors and ransomware groups, CVEs with CISA KEV and EPSS data,
  the threat intelligence glossary, case studies, published infostealer reports, and, for
  Dark Radar Intelligence customers, the organization's leak events, reports, scans and
  protected assets. Use when "Dark Radar", "darkradar", infostealer logs, leaked
  credentials, a threat actor, a malware family or a CVE come up.
---

# Dark Radar

Dark Radar is a threat intelligence platform focused on infostealer data and leaked
credentials. The `darkradar` MCP server bundled with this plugin acts as the signed-in
Dark Radar user and exposes only the tools that account can use.

## Choosing a tool

| You want to | Use |
|---|---|
| Explain a security term | `glossary_search`, then `glossary_get_term` |
| Profile an infostealer family | `malware_list_families`, then `malware_get_family` |
| Profile a threat actor or ransomware group | `threat_actor_search`, then `threat_actor_get` |
| Check a CVE, its KEV status, EPSS score and affected versions | `vulnerability_get`; recent, known-exploited or critical CVEs with `vulnerability_list` |
| Read how a past incident unfolded | `academy_list_cases`, then `academy_get_case` |
| Read a published monthly infostealer report | `reports_list`, then `report_get` |
| See which tools Dark Radar integrates with | `integrations_list` |
| See what each Dark Radar product covers | `products_list`, then `product_get` |
| Review the organization's leak events, reports, scans or assets | the `corporate_*` and `ti_*` tools listed by the server |

## Working practices

1. **Search before you fetch.** The `get` tools take an id or slug returned by the matching
   `list` or `search` tool. Do not guess ids or slugs.
2. **Pass `lang`** (`en`, `tr` or `az`) when the user writes in Turkish or Azerbaijani.
3. **Confirm changes.** Tools that change data (updating a leak event, starting or cancelling
   a scan, creating or deleting protected assets) carry `destructiveHint` or are not
   read-only. Ask the user before calling them.
4. **Cite the source.** Answers built from these tools come from Dark Radar; say so.
5. **Handle access errors plainly.** A missing scope or subscription returns an error that
   names what is missing; report it to the user instead of retrying.
