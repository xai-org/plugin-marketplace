# GoMind plugin for Grok Build

Persistent memory and knowledge graph for AI agents, via GoMind's hosted MCP server.

Installing this plugin wires Grok Build to `https://mcp.gominddb.com`. The first memory tool call opens a browser for OAuth. There is no API key to paste and no local process to run.

## What it does

| Tool | Purpose |
|---|---|
| `remember` / `remember_many` | Store facts (namespaced `type:id` entities). `remember_many` is async; poll with `get_job` |
| `get_job` | Check background `remember_many` job progress |
| `recall` | Search memory by meaning |
| `recall_connections` | Walk the graph around an entity |
| `update` | Rewrite an existing fact by subject, predicate, and ref |
| `list_collections` | List collection codes in the signed-in org |
| `get_collection_schema` | Read collection mode and schema |
| `forget` / `forget_many` / `forget_entity` | Delete a fact, a batch, or an entity |
| `file_create` / `file_create_many` | Create file records and get upload URLs |
| `file_get` / `file_list` | Read or list files |
| `file_update` / `file_delete` | Rename, replace, or delete a file |

Facts are scoped to the organization. The assistant can use any collection the signed-in user can access. Omit `collection` for the default bucket.

## Install

In Grok Build, run `/plugin` and search for **gomind**.

On first use, approve the GoMind OAuth prompt. Pick the organization. Read access stays on; turn on writes if the assistant should save facts or files.

## Network

- MCP: `https://mcp.gominddb.com` (Streamable HTTP)
- OAuth: `https://api.gominddb.com` / dashboard `https://app.gominddb.com`

## Credentials

User OAuth (`facts:read`, `facts:write`, `files:read`, `files:write`). No secrets in this plugin. API keys exist for SDKs and are not the Grok path.

## Docs

- Setup: https://gominddb.ai/en/docs/connect/grok
- MCP reference: https://gominddb.ai/en/docs/mcp
- Privacy: https://gominddb.ai/en/privacy
- Terms: https://gominddb.ai/en/terms
- MCP Registry: `com.gominddb/gomind`

## License

MIT
