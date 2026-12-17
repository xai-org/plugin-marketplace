# Lighthouse Memory

Save selected facts, preferences and project decisions in a Lighthouse Memory workspace. Find records across coding sessions by keyword, meaning or tag.

## Connect

1. Sign in at [Lighthouse Memory](https://memory.lighthouse.storage/) and configure storage once in the dashboard. Check your remaining allowance. A 14-day trial and paid plans are available.
2. Install Lighthouse Memory from the Grok Build marketplace. Authorize the remote MCP connection with OAuth in your browser. Keep storage keys in the dashboard and out of prompts.
3. Test in a dedicated workspace with sample data. For example, ask “Save the decision that the Cedar demo uses UTC in Lighthouse Memory with the tag cedar-demo.” In a new session, ask “Which time zone did we save for the Cedar demo? Search Lighthouse Memory for cedar-demo.”

## Access and data

The plugin connects to `https://memory-api.lighthouse.storage/mcp`. It includes no local scripts, hooks or credentials. The service exposes tools to read, write, share and forget records, manage storage keys and maintain indexes. Review write and sharing requests before approving them. Deletion behavior depends on the storage backend.

Batch sync accepts entries selected for import. This plugin schedules no background jobs. A client can optionally schedule imports. Workspace preferences for individual saves are separate.

[Setup guide](https://docs.lighthouse.storage/memory/mcp/overview) · [Privacy](https://memory.lighthouse.storage/privacy/) · [Service terms](https://memory.lighthouse.storage/terms/)

The connector configuration and this README are licensed under MIT. The hosted service is governed by its own terms.
