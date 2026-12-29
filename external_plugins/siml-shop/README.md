# Siml

Find products across many online stores that deliver in the United States, compare flights and hotels, and follow what you ordered, from inside your chat app. Describe what you want, paste a product page or share a photo. Siml answers with a short list: the store, the price and a link for each option.

## What it does

- Searches products, flights and hotels. No account is needed for that.
- Opens a payment page on app.siml.sh for a product you chose. You check the item and the full price there and pay yourself.
- Shows your own Siml orders and whether they shipped, and sends a refund request, after you connect your Siml account.

## What it sends

The plugin holds no program of its own. It connects your app to one server, `https://app.siml.sh/api/mcp`. Siml receives the search words, links or pictures your app sends to it, and the order you ask about. It does not ask for your conversation, your card number or your exact location. Siml may earn money from a store when you buy. That does not change the order of the results.

Read the [Privacy Policy](https://app.siml.sh/privacy) and the [Terms of Service](https://app.siml.sh/terms). For help, open [Support](https://app.siml.sh/privacy/support) or write to info@siml.sh.

## Install

| App | How |
| --- | --- |
| Claude | claude.ai/customize/connectors, Add, Add custom connector, `https://app.siml.sh/api/mcp` |
| Claude Code | `claude mcp add --scope user --transport http siml https://app.siml.sh/api/mcp` |
| Claude Code, with the skill | `claude --plugin-dir ./siml-shop` from a copy of this folder |
| ChatGPT | chatgpt.com/plugins, the plus button, Add custom MCP server, `https://app.siml.sh/api/mcp` |
| Codex | `codex mcp add siml --url https://app.siml.sh/api/mcp` |
| Grok | grok.com/connectors, New Connector, Custom, `https://app.siml.sh/api/mcp` |
| Grok in the terminal | `grok mcp add --transport http siml https://app.siml.sh/api/mcp` |
| Grok Build, with the skill | copy this folder to `~/.cursor/plugins/local/siml-shop` |

Try: "Find a 12 inch cast iron skillet under $40", "What is a good carry-on backpack under $80?", "Where is my last order?"
