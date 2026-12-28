# traxy for Claude

Research people and companies, work from imported lists, and draft campaigns you review in traxy. Every message needs your approval, and campaigns launch in the traxy app.

## Opt-outs and consent

traxy helps you reach people who match your ideal customer profile. Nothing is sent without your approval: you review messages or campaigns before they go out. When a lead replies asking to stop or unsubscribe, traxy removes them from the campaign and cancels every message still queued for them, and they won't be contacted again. Every email traxy sends includes an unsubscribe line. Sending also stays within each channel's own limits.

This folder is the Claude plugin, version 0.2.1. It connects to the traxy MCP server at https://api.traxy.ai/api/v1/mcp/claude. Sign-in is OAuth, using the metadata the server publishes. This folder does not read a value from the machine. It has no request headers.

Close your next deal.

Three skills are included. `skills/traxy-account` reads the ideal customer. `skills/traxy-leads` keeps imported lists tidy. `skills/traxy-workspace` covers the team and billing.

Limits:
Claude cannot launch a campaign, turn one on, or switch on automatic sending.

Submit this folder to the Claude plugin directory. The repository root is the package for Cursor, Grok Bot, and Codex, and it uses a different server. The chatgpt/ folder is the ChatGPT package.

## Docs and support

Documentation is at https://docs.traxy.ai. Email support@traxy.ai, or use the contact form at https://traxy.ai/contact.
