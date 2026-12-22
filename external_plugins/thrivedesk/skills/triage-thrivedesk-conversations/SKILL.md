---
name: triage-thrivedesk-conversations
description: Find, read and sort ThriveDesk conversations. Search inboxes, summarize a thread, look up a contact, then tag, assign, set the status or move a conversation.
---

# Triage ThriveDesk conversations

Use this skill after the ThriveDesk MCP server is connected. See the `connect-thrivedesk-mcp` skill.

## Find a conversation

1. List the inboxes that the person can reach. The connection sees only the inboxes that the person belongs to.
2. Search conversations by inbox, status, assignee, tag or text.
3. Open the full thread of the conversation that you need.

A ticket number such as #2841 is not the internal id. Always search for the ticket first. Then act on the result.

## Look up a customer

Search contacts by name or email. Open a contact to see their recent conversations. Create or update a contact only when the person asks.

## Sort work

These actions change a conversation. None of them sends a message to the customer:

- Tag.
- Assign to a teammate.
- Set the status. You can also snooze.
- Set custom fields.
- Move to another inbox.
- Add an internal note.

Bulk work is fine. For example, to tag every unassigned refund request with `needs-finance`, search first, show the matches to the person, then tag them.

## Rules

- Do an action only if the permission is on. If a tool is refused, tell the person which permission is missing. Do not try to work around it.
- Show the person what you changed. Each change appears in the thread under the person's name.
- Forwarding to an external address sends a message at once. Treat it like a reply. See the `reply-to-thrivedesk-customers` skill.
- Do not read conversations that the task does not need.
