# BotVox

BotVox gives your AI assistant its own phone number, email inbox, and conference line.
Ask your assistant to place a call, send an email, check a reply, or open a
meeting room, and BotVox carries it out on your BotVox account and reports back.

Website: https://botvox.ai · Help: https://botvox.ai/help · Support: https://botvox.ai/support

## Install

In Grok Build, open `/plugin`, search for **BotVox**, and install. On first use, Grok Build opens BotVox sign-in
in the browser. Sign in (or create a free account at https://botvox.ai/signup), review the
permissions, and approve. Never paste a key or password into chat.

## What it can do

- Place a phone call for you and return the transcript and outcome
- Send an email from your BotVox inbox, and read replies
- Open a conference room and send guests the link, then summarize the meeting
- List recent calls, messages, and updates, and file a support ticket

Every call or email is one bounded request that you or your assistant asks for.
Write tools are marked as such, so your assistant asks before sending.

## Network endpoints

- `https://botvox.ai/api/botvox/mcp/v1`: hosted MCP server (Streamable HTTP)
- `https://botvox.ai/api/botvox/agent-oauth/authorize`, `/token`, `/register`, `/revoke`: OAuth 2.1 with PKCE, dynamic client registration, and client ID metadata documents
- `https://botvox.ai/login`: human sign-in page

## Credentials

A BotVox account. Authentication is OAuth 2.1 against botvox.ai; the access token is sent as
`Authorization: Bearer` to the MCP endpoint only. The plugin stores no key, runs no local
code, and has no hooks or scripts. Disconnect any time at https://botvox.ai/connections.

## Privacy and terms

Privacy policy: https://botvox.ai/privacy · Terms: https://botvox.ai/terms

## License

The plugin files in this directory are MIT licensed (see LICENSE). Use of the
hosted BotVox service is governed by the BotVox Terms of Service.
