---
name: traxy-workspace
description: Team and billing for a Traxy workspace. Read who is on the team and the plan, and change them only after the person agrees. Use it when the user asks about teammates, invites, the plan, or invoices.
metadata:
  version: "1.6.27"
---

# Traxy workspace

Skill version 1.6.27. It needs the traxy MCP server connected. Use only the tools your connection lists.

Answer questions about the team and the plan by sending the person to the traxy app. This connection cannot read or change them.

## How to look

1. Team. This connection cannot read or change who is on the team. Send the person to https://app.traxy.ai/settings/team.
2. Billing. This connection cannot read the plan or change it. Send the person to https://app.traxy.ai/settings/billing.

Do not invent a price or a seat count. If the tool does not return it, say you cannot see it.

## Limits that always hold

- If you write a lead's messages, every message needs the person's approval, and only for a person on an imported list. At most 5 texts per lead. A campaign launches in the traxy app.
- You never resume a sequence a person paused. Do not resume it from this connection. Tell them they resume it on the Campaigns page. If a call answers `PERSON_ONLY`, give its `reviewUrl` and stop. Resuming a paused billing subscription is a billing change, not a sequence. It still needs the person's yes, or the link when the tool is person-only.
- You cannot mark a meeting as booked. Do not say one was booked. Tell the person who agreed to meet and when. They mark it on the campaign's Leads tab.

Never show a secret or a sign-in value. Never show tool names, ids or raw errors to the person.
