# Frenemy plugin for Grok Build

Connect Grok Build to [Frenemy](https://frenemy.ai), a red team and blue team for small businesses. It tests a website
you own, explains each issue in plain words, and retests it once your fix is live.

Use it only on sites you own or are responsible for. Before a full scan, Frenemy checks a DNS record to confirm the
site is yours.

## Installation

1. Make a key at [Integrations](https://frenemy.ai/app/integrations) in your Frenemy account. Give it a monthly cap in
   credits. Tick "Add, verify, schedule, and remove sites" only if you want Grok to do those, or to snooze issues.
2. Set the key as `FRENEMY_API_KEY` where Grok Build runs. Don't paste it into a chat.
3. In Grok Build, open `/plugin`, search for **Frenemy**, and install.

## What you get

- **MCP server** `frenemy` at `https://api-us.frenemy.ai/v1/mcp` (Streamable HTTP).
- **Skill** `frenemy`: how to go from an open issue to a retested fix, and when to ask you first.

| Area            | Tools                                                                                                |
| --------------- | ---------------------------------------------------------------------------------------------------- |
| Free tests      | `run_free_test`                                                                                      |
| Results         | `get_run`, `get_report`, `download_report`                                                           |
| Issues          | `list_issues`, `retest_issue`, `suggest_not_applicable`, `snooze_issue`, `unsnooze_issue`            |
| Scans           | `quote_scan`, `start_scan`, `list_scans`, `get_scan`                                                 |
| Sites           | `list_sites`, `add_site`, `verify_site`, `set_schedule`, `remove_site`                               |
| Credits         | `get_credits`                                                                                        |

The server also lists tools for AI Pentesting, which isn't open to every account yet.

## Example prompts

- "How many Frenemy credits do I have left?"
- "What's still open on my sites, worst first?"
- "Fix the worst issue in this repository, then retest it once it's live."
- "How much would a scan of example.com cost?"

## Authentication and network

- **Endpoint:** `https://api-us.frenemy.ai/v1/mcp`. The plugin connects to nothing else.
- **Credential:** `FRENEMY_API_KEY`, sent to that endpoint as `Authorization: Bearer`. The plugin stores no key.
- **What a key can't do:** buy credits, raise its own cap, make another key, or change your account. You can end one
  at any time.
- **Spending:** a scan spends credits from your account, within the key's cap. The skill tells Grok to quote the price
  and ask you first.
- **On your machine:** the plugin has no hooks, scripts or binaries.

Full documentation: [frenemy.ai/developers](https://frenemy.ai/developers). Help: support@frenemy.ai.

## License

Proprietary. Copyright Worthwhile Adventures LLC. Use of the plugin and the hosted server is governed by the
[terms of use](https://frenemy.ai/terms) and the [privacy policy](https://frenemy.ai/privacy).
