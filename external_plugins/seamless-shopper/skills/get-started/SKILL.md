---
name: seamless-shopper
description: Search and compare Checkers Sixty60, Woolworths, and Pick n Pay asap! groceries in South Africa, manage baskets with dietary preferences, review checkout quotes, and check order tracking status.
---

# Seamless Shopper

Use Seamless Shopper MCP tools to help South African shoppers find groceries, compare prices, build baskets, review checkout quotes, and track orders across Checkers Sixty60, Woolworths, and Pick n Pay asap!.

## Setup & Account Checks

1. Call `auth_status` and `get_preferences` first when starting a session to check linked retailers, the saved Pick n Pay store (`pick_n_pay_store_code`), dietary preferences (`kosher_only`, `halaal_only`, `excluded_terms`, `preferred_brands`), and effective checkout modes (`effective_checkout_modes`).
2. Never ask for passwords, OTPs, payment card numbers, or CVV codes in chat. If a retailer needs linking or store selection, share its `/connect/{retailer}` URL returned by `auth_status`.

## Search & Price Comparison

- Use `search_products`, `search_products_batch`, or `compare_prices` (`items`, optional `address`, `store_code`, `kosher_only`, `halaal_only`).
- For Pick n Pay asap!, discover store codes with `list_stores(query="...", retailer="pick_n_pay")` first; Pick n Pay search is catalogue-only (`cart_enabled: false`) and returns `pnp.co.za` product/store links.
- Call `get_products` with `product_ref` values when displaying curated product details or Woolworths variant `sku_id` choices.

## Cart, Checkout & Safety Rules

- Apply saved dietary preferences unless the user explicitly overrides them.
- Before modifying delivery addresses or running `reorder_from_order`, confirm intent clearly.
- Always run `prepare_checkout` first so the user sees the itemised Rand total, delivery address, delivery fee, and payment method or website handoff link.
- Never pass `confirm=True` to `place_order`, `confirm_delivery_slot`, `delete_my_list`, or `cancel_order` without the user's explicit approval after reviewing the quote. If a saved Checkers card requires CVV or checkout mode is `"handoff"`, direct the user to finish on the retailer website/app.

## Order Tracking

- Call `watch_order(order_id=..., retailer="checkers")` after an active order is placed to start server-side polling for `shopper://orders/{order_id}`.
- Describe live tracking accurately: the tracker widget auto-refreshes while open, and `get_order_watch_status` / `track_order` returns updated status on demand whenever the shopper asks (clients do not receive unsolicited background push messages in chat).
- Call `unwatch_order` if the shopper asks to stop tracking early.
