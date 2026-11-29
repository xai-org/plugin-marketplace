---
name: gomind
description: >-
  Persistent knowledge graph via the hosted GoMind MCP server.
  Use when the user wants to remember facts, recall stored knowledge,
  walk entity connections, list memory collections, manage files, or forget.
---

# GoMind

Use the bundled `gomind` MCP server at `https://mcp.gominddb.com`. Auth is browser OAuth on first tool call. Never ask the user to paste an API key for this plugin.

## Entity IDs

Always use namespaced IDs: `type:id` (example `person:maya`, `project:atlas`). Do not invent facts that were not recalled.

## Collections

Call `list_collections` before writing to a named collection. Omit `collection` or pass `""` for the default bucket. Pass a code to target another collection the user can access. Use `get_collection_schema` to read that collection's mode and schema.

## Index

Before writing, recall `index:<code>` (`index:default` for the default bucket) and follow it. If that subject has no facts, create `readme` and `storage_rules` for how to use the collection. When rules change, update that fact; do not add a second copy.

## Tools

- `remember` / `remember_many` — write facts (`remember_many` is async; poll with `get_job`)
- `get_job` — background job progress
- `recall` — search by meaning
- `recall_connections` — graph walk from an entity
- `update` — rewrite a fact by subject, predicate, and ref
- `list_collections` — collection codes for this org
- `get_collection_schema` — collection mode and schema
- `forget` / `forget_many` / `forget_entity` — delete (destructive)
- `file_create` / `file_create_many` / `file_get` / `file_list` / `file_update` / `file_delete` — organization files

Prefer MCP tools over guessing. Docs: https://gominddb.ai/en/docs/mcp
