# Seamless Shopper for Grok Build

Search and compare South African groceries across **Checkers Sixty60**, **Woolworths**, and **Pick n Pay asap!**, manage baskets with saved dietary filters, review checkout quotes before confirming orders, and track active deliveries through the hosted [Seamless Shopper MCP server](https://shopper.goseamless.co.za).

> Seamless Shopper is an independent consumer assistant operated by GoSeamless and is not affiliated with Checkers Sixty60, Woolworths, or Pick n Pay.

## Installation

Open `/plugin` in Grok Build, search for **seamless-shopper**, and install. Authorize with your GoSeamless account over OAuth 2.1 when prompted, then connect your preferred retailers at:

- `https://shopper.goseamless.co.za/connect/checkers`
- `https://shopper.goseamless.co.za/connect/woolworths`
- `https://shopper.goseamless.co.za/connect/pick_n_pay` (select a store for advertised shelf pricing)

No API keys or retailer credentials are stored in this plugin.

## Components and permissions

This plugin bundles one hosted Streamable HTTP MCP server (`https://shopper.goseamless.co.za/mcp`) and one workflow skill (`skills/get-started/SKILL.md`). It contains no local scripts, executables, or lifecycle hooks.

- **50 remote MCP tools** with explicit `readOnlyHint`, `destructiveHint`, `idempotentHint`, and `openWorldHint` annotations.
- **Checkout safeguards:** `prepare_checkout` runs a read-only dry run producing a short-lived cart-bound confirmation token; `place_order` and `confirm_delivery_slot` are marked destructive and require explicit user confirmation (`confirm=true`), and credit card numbers or CVV security codes are never collected in chat. Users and hosts can also configure `"handoff"` checkout mode per retailer and platform via `set_preferences(checkout_modes=...)`.
- **Live order tracking:** `watch_order` starts server-side status polling that updates `shopper://orders/{order_id}` and auto-refreshes the tracker widget while open; `get_order_watch_status` returns cached status updates anytime in chat (chat clients do not receive proactive background push notifications).

## Network and authentication

- `https://shopper.goseamless.co.za/mcp`: hosted MCP server (Streamable HTTP + OAuth 2.1 Resource Server metadata).
- `https://accounts.goseamless.co.za`: GoSeamless OAuth 2.1 authorization server (dynamic client registration, PKCE S256, refresh tokens).
- `https://shopper.goseamless.co.za/connect/{retailer}`: out-of-band retailer linking pages so retailer passwords and OTPs are never entered in chat.

## Support and policies

- Support: `support@goseamless.co.za` · https://shopper.goseamless.co.za/support
- Privacy Policy: https://shopper.goseamless.co.za/privacy
- Terms of Use: https://shopper.goseamless.co.za/terms
