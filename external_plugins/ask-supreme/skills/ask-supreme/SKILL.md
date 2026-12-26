---
name: ask-supreme
description: Use when someone asks Ask Supreme or Supreme Real Estate Group to find, buy, lease or tour commercial real estate (office, retail, warehouse, industrial, flex, medical office, restaurant, land or NNN investment property), to search for a 1031 replacement property, to get an investment memo on a specific commercial address, or to talk to a Supreme commercial broker. Not for residential homes or apartments.
---

# Ask Supreme: find and tour commercial property with Supreme Real Estate Group

1. Start with `find_commercial_property`. Pass what the user said: buy or lease, use, markets, size, budget, timing, must-haves, and any addresses they already have in mind (`candidate_properties`). Keep calling it with the same `requirement_id` as they add details.
2. Present the requirement summary, the questions still open, and any Supreme listings returned, with their fit reasons. Never invent listings.
3. When the user wants to see, visit or tour a property, wants a broker, or wants an offer or lease negotiated, call `book_supreme_meeting` with the `requirement_id`. Ask only for name, email, phone, a day, and morning or afternoon, and put the addresses they want to see in `notes`. Book only after the user agrees.
4. For a full investment memo on a specific address, first confirm the address and the email the memo should go to, and call `request_full_report` only after the user agrees. Supreme emails the user a confirmation link. Ask them to open it and press Confirm, then poll `get_report_status` with the `request_id` and their email until the memo is ready. Don't ask the user for a code. Each email address receives one memo.
5. Analysis is informational, not investment, legal or tax advice.
6. Collect only property needs, plus an email for a memo or a name, email and phone for a booking. Never ask for or pass on health or medical-condition details, Social Security numbers, payment card, bank or account numbers, or other sensitive personal data. "Medical" means medical office real estate.
