# AskMyEV for Grok Build (formerly Cursor)

Connects Grok Build, formerly Cursor, to [AskMyEV](https://askmyev.com), a hosted MCP server for your own Tesla's data: battery, range, charging sessions, tire pressures, alerts and saved history.

- Remote server: `https://askmyev.com/mcp` (Streamable HTTP, OAuth 2.1 with PKCE). You sign in on Tesla's own page the first time it connects. We never see your Tesla password.
- Read-only by default. Location and car controls stay off unless you turn them on yourself in your AskMyEV account page.
- Pricing: either pass starts with a 7-day free trial. You can also buy now.

## Pricing

Try either pass free for 7 days ($0 today, card required), or buy now. Unless you cancel during the trial, your card is charged on day 7 for the pass you picked.

- **1 Year Pass:** $49 per year for up to 3 cars. Renews every year at $49 until you cancel.
- **Lifetime Pass:** $149 per car, paid once.

Every pass has a 30-day money-back guarantee. Current pricing: https://askmyev.com/#pricing

## Setup

Installing the AskMyEV plugin adds the remote MCP server for you. When Grok Build asks you to sign in, follow step 4 below. To set it up manually:

1. Open (or create) `~/.cursor/mcp.json` in your home folder. To add AskMyEV to one project only, use `.cursor/mcp.json` in that project instead.
2. Add this entry under `"mcpServers"` and save. No API key or headers are needed.

   ```json
   {
     "mcpServers": {
       "askmyev": { "url": "https://askmyev.com/mcp" }
     }
   }
   ```

3. Open Customize, then MCPs, turn AskMyEV on, and continue when it asks you to sign in.
4. Sign in with Tesla when AskMyEV opens. You see your own car's battery, range and tires before adding a card.

Setup guide with pictures of every screen: https://askmyev.com/connect-tesla-to-cursor/
All setup guides: https://askmyev.com/setup/ · Privacy: https://askmyev.com/privacy/ · Support: support@askmyev.com
