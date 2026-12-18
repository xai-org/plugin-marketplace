# Allotr plugin for Grok Build

Connects your AI agent to [Allotr](https://allotr.xyz), payment infrastructure for AI agents.
The agent can pay [x402](https://x402.org) APIs per request in USDC on Base, within limits you
set. Your money stays in your own wallet: you give the agent a grant with a daily and a total
limit, and those limits are enforced on-chain by the SpendController contract.

## Installation

In Grok Build, open `/plugin`, search for **Allotr**, and install. On first connection, Grok opens
the Allotr sign-in page in your browser:

1. Sign in with an email code or a wallet. A new email or wallet creates an account.
2. Link a wallet and approve the connection with a wallet signature.
3. In the Allotr panel (`https://app.allotr.xyz/app/`), give a grant: a daily and a total limit
   in USDC. It takes two wallet signatures and no ETH.

No API key is needed and nothing should be pasted into chat.

## What you get

- **MCP server** `allotr` at `https://app.allotr.xyz/mcp` (Streamable HTTP, OAuth 2.1 with PKCE
  and dynamic client registration).
- **Skill** `allotr`: how to run a paid task well (start with a budget, give each sub-agent a
  share, check prices first, pass approval requests to the user, close the task).

### Tools

| Tool | What it does |
|---|---|
| `start_task` | Starts a task with a total budget in USDC and returns its task number |
| `allocate_budget` | Gives a sub-agent a share of the task budget |
| `release_budget` | Takes back the unused part of a sub-agent's share |
| `list_services` | Lists verified sellers and searches the x402 Bazaar catalog (free) |
| `paid_fetch` | Calls an x402 service and pays it from the sub-agent's share |
| `check_budget` | Shows spent, pending and remaining amounts per sub-agent |
| `end_task` | Closes the task; with `refund: true` sends the remaining balance back to your wallet |

Every tool carries MCP annotations (`readOnlyHint`, `destructiveHint`, `idempotentHint`).
`paid_fetch` and `end_task` are marked destructive because they move real USDC.

## Example prompts

- "Start a task with a 0.20 USDC budget and get the weather for Izmir from a paid API."
- "Search for paid news APIs and tell me their prices before buying anything."
- "Check my budget."
- "End the task and send the money back to my wallet."

## Safeguards

- Daily and total limits on-chain; revoke a grant at any time from the panel.
- Payments above an approval threshold you set (default 25% of the task budget) wait for your
  wallet signature in the panel. The agent can't approve them.
- Unusual spending pauses the sub-agent; sellers with repeated failed deliveries are blocked.
- Optional verified-sellers-only mode.

## Authentication and network

The plugin connects only to `https://app.allotr.xyz`.

Network endpoints:

- `https://app.allotr.xyz/mcp`: hosted MCP (Streamable HTTP)
- `https://app.allotr.xyz/authorize`, `/token`, `/register`, `/revoke`: OAuth 2.1 + DCR
- `https://app.allotr.xyz/.well-known/oauth-authorization-server`,
  `/.well-known/oauth-protected-resource`: discovery metadata
- `https://app.allotr.xyz/app/`: the panel, for grants, approvals and settings

Paid calls go from the Allotr server to the seller URL the agent chose (https only, public
addresses only, no redirects followed).

Credentials: an Allotr account and a wallet holding USDC on Base. The plugin stores no key on
your machine and requests no filesystem or shell access.

## Fees

0.25% of what the agent spends, plus 0.01 USDC to create a grant. Revoking is free. Allotr is in
open beta on Base; grants are capped at 100 USDC. Details: https://allotr.xyz/pricing/

## Testnet

To try it with test USDC on Base Sepolia, point `.mcp.json` at `https://testnet.allotr.xyz/mcp`
instead.

## License

Apache-2.0 for the files in this plugin. Use of the hosted service is governed by the
[Allotr terms](https://allotr.xyz/terms/) and [privacy policy](https://allotr.xyz/privacy/).
