# Neon plugin for Grok Build

The Neon agent skills and the Neon MCP Server for [Neon](https://neon.com) Serverless Postgres and its backend services.

## Installation

In Grok Build, open `/plugin`, search for **neon**, and install. On first connection, Grok opens the Neon sign-in in your browser. No API key is needed.

## What you get

- **MCP server** `neon` at `https://mcp.neon.tech/mcp` (Streamable HTTP, OAuth).
- **Skills:** `neon` (platform overview and routing), `neon-postgres`, `neon-auth`, `neon-functions`, `neon-object-storage`, `neon-realtime`, and `neon-ai-gateway`.

## Source

The skills are copied from [neondatabase/agent-skills](https://github.com/neondatabase/agent-skills) `skills/` at version 3.1.4 (commit `fdfb165`). Changes go there first. Licensed Apache-2.0.
