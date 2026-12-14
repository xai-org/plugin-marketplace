# itmly plugin for Grok Build

Know your stuff, just by asking.

[itmly](https://itmly.app) keeps a calm, complete record of the things you own: what you bought, where it lives, what it is worth, and who has borrowed it. This plugin connects Grok Build to your itmly catalogue so you can look things up and keep it current without leaving Grok Build.

## What you can ask

- "Where's my camera gear?"
- "What's my collection worth?"
- "Mark the drill as lent to Sam until Friday."
- "Find the items that still need a photo, and fill them in."

## Installation

In Grok Build, open `/plugin`, search for **itmly**, and install. The first time Grok Build uses it, you will be asked to sign in to itmly and approve access.

To connect by hand instead, add a custom connector with this server URL:

```
https://itmly.app/api/mcp
```

## Authentication and network endpoints

The plugin connects only to the hosted itmly server, operated by Holy Schmitt Studios LLC.

- `https://itmly.app/api/mcp`: the hosted MCP server (streamable HTTP).
- `https://clerk.itmly.app`: sign-in and token issuing for itmly accounts (OAuth 2.1 with PKCE). The protected resource metadata is at `https://itmly.app/.well-known/oauth-protected-resource/api/mcp`.

Credentials: an itmly account. You sign in on an itmly screen, so your password never reaches Grok. The plugin stores no passwords, API keys or tokens, and ships no hooks, scripts or skills.

Scopes: reading works with the basic connection. Changes need the optional `itmly:write` scope, which you approve separately. Larger changes show a preview and wait for your confirmation. Deleting an item for good is not offered through the connector.

## Your data

- It can see only the items, collections and locations in your own account. Share links are never returned.
- itmly does not receive your conversation. It receives the requests your assistant sends, and returns the result.
- Values in your catalogue are your own records, not an appraisal, and shouldn't be relied on for an insurance claim or other official purpose.

Full tool list and details: [itmly.app/mcp](https://itmly.app/mcp). Privacy: [Privacy Policy](https://itmly.app/privacy). Terms: [Terms of Service](https://itmly.app/terms).

## Support

[help@itmly.app](mailto:help@itmly.app) or [itmly.app/support](https://itmly.app/support).

## License

MIT, covering the files in this plugin. Use of the hosted itmly service is governed by the [Terms of Service](https://itmly.app/terms). See [LICENSE](LICENSE).
