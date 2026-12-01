---
name: voucher-magpie
description: >-
  Discount codes and deals from the Voucher Magpie MCP server, for shops in the UK
  (Voucher Magpie) and in the USA and 40 more countries (Promo Magpie), optionally sending
  half the commission to a charity, club or school the user picks. Relevant when the user
  asks for a discount code, voucher, promo code or deal, or mentions Voucher Magpie,
  Promo Magpie, vouchermagpie.co.uk or promomagpie.com.
---

# Voucher Magpie

The `voucher-magpie` MCP server bundled with this plugin returns discount codes and deals for shops in the UK (Voucher Magpie) and in the USA and 40 more countries (Promo Magpie), each with its terms, its end date and when it was last checked.

## Tools

- `search_offers`: codes and deals for a product, category or shop. `query` is the thing itself ("Adidas", "running shoes"); `sort` is relevance (default), ending_soon, newest or popular.
- `get_store_offers`: one shop's offers, delivery, returns and discount schemes.
- `list_stores`: shops by category or by saving.
- `list_charities`, `choose_charity`, `get_charity`: causes the user can support, confirming one (with its slug) and what it has raised.

## Parameters

- `country` is the shopper's two-letter country code (uk, us, de, fr, jp...). It defaults to uk.
- `charity` is the slug of a charity, club or school from `list_charities` or `choose_charity`. When it is passed, half of the commission on purchases through the returned links goes to that cause, at no cost to the shopper, and each offer's `supports_cause` names it (null when no cause is passed).
- `eligible` lists the groups the shopper belongs to (students, blue-light, armed-forces, key-workers) and leaves out offers only for other groups. Without it, each offer comes back with `only_for`.

## Results

- Codes are not included in results: a code's `reveal_link` is the page where the shopper sees it, and a deal's link opens the shop.
- Links in results are tracked links. Codes can stop working.
- The server receives only the parameters of each tool call, not the conversation.
