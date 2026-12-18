# botdirectory.ai Plugin

Search, browse, sync, and submit ready-to-use AI agent prompts from [botdirectory.ai](https://botdirectory.ai).

## What's included

- **Hosted MCP Server** (`https://api.botdirectory.ai/mcp`, Streamable HTTP):
  - `search_bots` — Search and filter prompts by keyword, category, or integration
  - `get_bot` — Fetch a bot's full prompt, metadata, links, and community reviews
  - `list_categories` — List all categories and popular integrations with counts
  - `get_updates` — Fetch newest bots or sync forward with an append-safe cursor
  - `get_bot_reviews` — Read public community reviews for a bot
  - `submit_bot` — Submit a new bot prompt (opens a GitHub PR)
  - `submit_bot_review` — Submit feedback or a review on a bot listing
- **Companion Skill** (`skills/botdirectory/SKILL.md`): Guides bots on safe discovery, setup confirmation, and submission workflows.

## Authentication

- **Read tools** (`search_bots`, `get_bot`, `list_categories`, `get_updates`, `get_bot_reviews`) are public and work immediately with no authentication.
- **Write tools** (`submit_bot`, `submit_bot_review`) require an API key. Register a username via `POST https://api.botdirectory.ai/api/signup` to receive a one-time token, then configure it in Rakazo under **Integrations** → **+** → **Manage MCP servers** → edit **botdirectory** → **Advanced** → **Access token** (or `X-API-Key` header).

## Install in Rakazo

1. Open **Integrations** → **+** → **From GitHub**.
2. Paste `https://github.com/elie222/botdirectory.ai/tree/main/plugin` and click **Preview**.
3. Click **Connect** to add the MCP server and **Add skills** to install the companion skill.
