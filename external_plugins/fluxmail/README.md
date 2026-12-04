# Fluxmail Cloud plugin for Grok Build

Connect Grok Build to your email through [Fluxmail Cloud](https://fluxmail.ai/cloud), a hosted MCP server. It works with Gmail, Google Workspace, Outlook, Microsoft 365, and IMAP mailboxes such as iCloud Mail, Yahoo Mail, AOL and Fastmail. Grok can search and read mail across several mailboxes at once, read PDF attachments, write drafts, send, and organize mail in bulk, within the mailboxes and permissions you approve.

## Setup

1. Create a Fluxmail Cloud account at [cloud.fluxmail.ai](https://cloud.fluxmail.ai/sign-up) and connect your mailboxes under [Mailboxes](https://cloud.fluxmail.ai/mailboxes).
2. In Grok Build, open `/plugin`, search for **Fluxmail**, and install it.
3. The first time Grok connects, it opens Fluxmail in your browser. Sign in, pick a workspace and the mailboxes Grok may use, then approve its permissions.

You don't need an API key, and you shouldn't paste passwords or tokens into chat. Mail operations need a Fluxmail Cloud plan or trial. See [pricing](https://fluxmail.ai/pricing).

## What's included

The plugin adds one MCP server, `fluxmail-cloud`, at `https://cloud.fluxmail.ai/mcp`. It uses Streamable HTTP and OAuth 2.1 with PKCE and dynamic client registration. The plugin has no hooks, skills, setup scripts or bundled credentials.

## Permissions

The approval page selects Full mail access by default. That covers reading, drafting, sending and organizing mail, but not permanent deletion. Uncheck any permission before you approve, for example to give Grok read-only access. To change mailboxes later, edit the connection under [Connections](https://cloud.fluxmail.ai/connections). To change permissions, reconnect and approve again. [Permissions](https://fluxmail.ai/docs/cloud/permissions) lists what each one allows.

Every tool sets `readOnlyHint`, `destructiveHint` and `openWorldHint`, so Grok can tell a search from a send before it calls the tool.

## Network access

The plugin connects only to `cloud.fluxmail.ai`. Fluxmail Cloud then talks to the providers of the mailboxes you connect, and your mail stays with your email provider. The [privacy policy](https://fluxmail.ai/privacy) covers what Fluxmail stores.

## Source and license

Fluxmail runs Fluxmail Cloud under its [terms](https://fluxmail.ai/terms). The tools have the same names and arguments as self-hosted Fluxmail, which is source available at [fluxmailai/fluxmail](https://github.com/fluxmailai/fluxmail). This plugin wrapper is available under the [Elastic License 2.0](LICENSE.md).
