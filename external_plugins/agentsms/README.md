# AgentSMS for Grok Build

Lets Grok send text messages (SMS): "send me a text when the tests pass", "send a text to Sarah that the deploy is done".

- **MCP server:** hosted, `https://agentsms.dev/mcp` (Streamable HTTP, OAuth 2.1 with dynamic client registration). Nothing runs locally.
- **Sign-in:** on first connect a browser page asks for your US mobile number; reply 1 to the confirmation text. No API key.
- **Network endpoints:** `https://agentsms.dev` only. **Credentials:** none stored by the plugin; the OAuth token is handled by Grok.
- **Tools:** `send_text`, `check_status`, `get_usage`, `list_contacts`, `invite_contact`, `remove_contact`.
- **Opt-in only:** only numbers that replied 1 can be texted; anyone can reply STOP.
- **Plans:** Free, 3 texts a day to yourself. Pro, $9/month for 500 texts across up to 20 opted-in people.

Docs: https://agentsms.dev/llms.txt · Privacy: https://agentsms.dev/privacy · Terms: https://agentsms.dev/terms · Source of these manifests: https://github.com/jverlee/agentsms-mcp

License: MIT (this plugin's manifests and docs).
