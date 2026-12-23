# Compabase

Polish company data for Grok Build: companies from the KRS and CEIDG registers, financial statements, management, beneficial owners, public tenders, EU funds, insolvency and sanctions records.

## Components

- **MCP server** `compabase`: hosted, Streamable HTTP, read-only data tools.
- **Skill** `compabase-company-research`: which tool to use for which question and how to quote sources.

## Setup

Sign in with a Compabase account (OAuth) when the client first connects. A free account is enough; it includes 100 API and MCP requests a month. Higher limits need a paid plan: https://compabase.com/pricing

## Network and credentials

- Endpoint: `https://compabase.com/api/mcp/connect`, used to run the tool calls. Sign-in also uses `https://compabase.com`.
- Credentials: an OAuth token with the `read` scope. The plugin reads no local files or environment variables and has no hooks or scripts.

## Example prompts

- Find the Polish company Orlen and show its registry details.
- Show revenue and net profit of KRS 0000028860 for the last three reported years.
- Has Budimex (KRS 0000001764) won public tenders recently?

Docs: https://compabase.com/docs/mcp/ · Privacy: https://compabase.com/privacy · License: MIT
