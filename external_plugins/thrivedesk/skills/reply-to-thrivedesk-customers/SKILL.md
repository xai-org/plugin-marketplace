---
name: reply-to-thrivedesk-customers
description: Draft, schedule or send a reply to a ThriveDesk customer. Draft first, send only when the person agrees, and retry without sending twice.
---

# Reply to customers in ThriveDesk

Use this skill when the task ends in a message to a customer. The ThriveDesk MCP server must be connected. See the `connect-thrivedesk-mcp` skill.

## What reaches the customer

These actions send a message at once:

- Reply to a conversation.
- Reply in live chat.
- Forward a conversation to an external address.

These actions never reach the customer:

- Add an internal note.
- Save or delete a draft.
- Create a conversation. This only stages it for the person to review and send.

A scheduled reply waits in a queue. It goes out at the time that was set.

## Workflow

1. Open the full thread. Read the whole conversation before you write.
2. Search the knowledge base for the facts that the answer needs. Do not guess prices, dates or policies.
3. Save the reply as a draft. Show the text to the person.
4. Send only after the person agrees, or if the person told you in advance to send.
5. Use a scheduled reply when the person wants a later time.

If the person did not say "send", draft. A draft waits in the conversation until a person approves it.

## Safe retries

Sending actions accept a request key. Attach one key to each message. If a call times out, retry with the same key. ThriveDesk then returns the first result and does not send a second time. Use a new key for a new message.

## Live chat

Accept a chat before you reply to the visitor. Close the chat when the issue is solved. A reply in live chat reaches the visitor at once, so check it before you send.

## Rules

- Replies and notes appear in the thread under the person's name. Write as that person would.
- If the connection has Read-only access, you cannot send. Tell the person and offer the text so they can send it.
- Do not put secrets, internal notes or other customers' data in a reply.
