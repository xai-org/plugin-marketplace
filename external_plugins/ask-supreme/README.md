# Ask Supreme plugin for Grok Build

Connect Grok Build to [Ask Supreme](https://asksupreme.com), the AI assistant of
Supreme Real Estate Group, LLC, a commercial real estate brokerage. It is for commercial
property only, not homes.

## Installation

In Grok Build, open `/marketplace`, find **Ask Supreme**, and install it. Or from a terminal:

```bash
grok plugin marketplace list    # if xai-org/plugin-marketplace isn't listed:
grok plugin marketplace add xai-org/plugin-marketplace
grok plugin install ask-supreme --trust
```

No sign-in, account or API key is needed.

## What you get

- **MCP server** `ask-supreme` at `https://mcp.thesreg.com/mcp` (Streamable HTTP, no auth).
- **Skill** `ask-supreme`: when to use each tool, what to ask the user, and what never to collect.

### Tools

| Tool | What it does |
|---|---|
| `find_commercial_property` | Turns a commercial property need (buy or lease, use, market, size, budget, timing, must-haves) into a structured search, lists the questions still open, and returns matching Supreme Real Estate Group listings with fit reasons. Tracks 45- and 180-day dates for 1031 exchange searches. Saves the search so it can be refined later. |
| `request_full_report` | Requests an investment memo on a specific property from CRElytics, Supreme's analysis partner. Called only after the user agrees. Supreme emails the user a confirmation link first; each email address can receive one memo. |
| `get_report_status` | Checks on a requested memo and returns it when ready. Read-only. |
| `book_supreme_meeting` | Books a consultation with a Supreme broker after the user agrees. Needs a name, email, phone, a day, and morning or afternoon. |

Coverage: NNN / net-lease investment and medical office real estate nationwide, with
partner brokers where needed; general leasing and sales in Hampton Roads, Virginia;
elsewhere, an introduction to a local commercial broker through a Supreme consultation.

## Example prompts

- "Find 3,000–5,000 SF of flex warehouse to lease in Chesapeake or Virginia Beach."
- "I need NNN replacement property under $2M for my 1031 exchange."
- "Book me a call with a commercial broker about office space in Norfolk."

## Network endpoints and credentials

- The plugin calls one endpoint: `https://mcp.thesreg.com/mcp`, Supreme's hosted MCP server.
  It ships no scripts, hooks, binaries or commands.
- Credentials: none. The plugin reads no files, tokens or environment variables.
- Data sent: only what the user shares for a search (property requirements) and, to book a
  consultation or receive a memo, their contact details. Supreme never asks for health,
  Social Security, payment card, bank or other sensitive personal information.

Analysis is informational and is not investment, legal or tax advice.

## Links

- Website: https://asksupreme.com
- Help: https://mcp.thesreg.com/help
- Privacy policy: https://mcp.thesreg.com/privacy
- Terms of use: https://mcp.thesreg.com/terms
- Support: invest@thesreg.com

## License

Proprietary. Use of the hosted MCP server is governed by the terms of use above.
