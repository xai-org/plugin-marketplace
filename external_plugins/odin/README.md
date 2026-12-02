# Odin plugin for Grok Build

Connect Grok Build to [Odin](https://www.joinodin.com), digital SPV and fund
administration for investors building at the frontier. Odin handles the legal structure,
investor onboarding, payments and post-close admin, with investors from 100+ countries
on the platform.

This plugin brings your Odin deals into Grok through the hosted Odin MCP server. Ask a
question, get the answer, act on it. No dashboards, no exports.

## Installation

In Grok Build, open `/plugin`, search for **Odin**, and install.

On first connection, Grok opens the Odin sign-in in your browser. Sign in with your
existing Odin login. No API key is needed and nothing should be pasted into chat.

You need an Odin account ([app.joinodin.com](https://app.joinodin.com)) that leads or
administers at least one deal or syndicate. Running a deal on Odin incurs a fee.

## What you get

- **MCP server** `odin` at `https://api.joinodin.com/mcp` (Streamable HTTP, OAuth 2.1).

Know where every deal stands:

- See your deals and syndicates, with terms, status and key dates.
- Get a funding summary: what's committed, what's paid in, and who still owes.
- Follow each investor from invitation through KYC, signing and payment.
- Check verification progress for the investee company and sellers.

Invite investors in minutes:

- Find people in your network and see who is ready to invest.
- Draft invitations with each investor's carry, sponsor fee and commitment, then send.
- Create, preview and archive shareable invite links.

Keep investors moving:

- Send a message to your investors, such as a nudge to those who haven't paid.

### Tools

| Area | Tools |
|---|---|
| Deals | `list_deals`, `get_deal`, `get_deal_funding_summary`, `get_deal_onboarding_summary`, `get_deal_counterparty_verification_status`, `get_deal_signature_block` |
| Investors | `list_deal_investors`, `get_investor` |
| Syndicates | `list_syndicates`, `get_syndicate_eligibility`, `get_member_eligibility` |
| Invitations | `search_invitable_investors`, `get_deal_invitation_defaults`, `stage_deal_invitation`, `stage_deal_invitations`, `list_staged_deal_invitations`, `update_deal_invitation`, `remove_staged_deal_invitation`, `send_deal_invitations`, `list_deal_invitations` |
| Invite links | `preview_deal_invite_link`, `create_deal_invite_link`, `list_deal_invite_links`, `archive_deal_invite_link` |
| Messages | `draft_deal_message`, `list_deal_message_drafts`, `discard_deal_message_draft`, `send_deal_message` |
| Discovery | `get_more_tools` |

## You stay in control

Nothing reaches an investor without your say. Invitations and messages are drafted
first, Grok shows you the recipients, terms and full message, and they are sent only
when you confirm. The plugin does not move money: no tool initiates, approves or
executes a payment or transfer.

## Example prompts

- "Which investors on my seed deal have committed but not paid?"
- "Invite Sarah and Tom at 20% carry - show me before sending."
- "Draft a payment reminder to everyone on my seed deal who hasn't paid in full."
- "How many of my syndicate members are ready to invest in a Delaware LP?"

## Authentication and network

The plugin ships one MCP server config and nothing else: no hooks, no scripts, no
skills, and no filesystem or shell access. Authentication is OAuth 2.1 authorization
code with PKCE; Grok handles the flow.

Network endpoints:

- `https://api.joinodin.com/mcp`: hosted MCP (Streamable HTTP)
- `https://api.joinodin.com/.well-known/oauth-protected-resource/mcp`: discovery metadata
- `https://auth.joinodin.com`: OAuth authorization server (discovery, client registration,
  authorize, token, revoke) and the human sign-in screen

Credentials: an Odin account. The plugin stores no API key. Access is per user and
matches your permissions in Odin: deal tools work only on deals you lead or administer,
and syndicate tools only on syndicates you lead or administer.

## Support

[hello@joinodin.com](mailto:hello@joinodin.com) or the
[Odin help centre](https://help.joinodin.com/hc/en-gb).

## License

MIT for the files in this plugin. Use of the hosted MCP server is governed by the
[Odin terms](https://www.joinodin.com/terms-and-conditions) and
[privacy policy](https://www.joinodin.com/privacy).
