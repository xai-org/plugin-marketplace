---
name: setup
description: Sets up MotionMedia in a mobile app from start to finish. Use when someone wants to add MotionMedia Relay to an iPhone or Android app, connect billing to MotionMedia, make its ad links, update its SDK, or finish or repair a MotionMedia setup.
---

# Set up MotionMedia

Take the person from nothing to a working setup. Say clearly which steps only they can do.

1. **Look at the project first**, if it is open. Find what it is built with, its bundle ID or package name, what handles purchases (RevenueCat, Superwall, StoreKit or Google Play Billing) and whether another attribution SDK is installed. Without a project, ask for the framework and the billing service.
2. **Plan.** Call `plan_setup` with what you found and give the plan in two or three sentences.
3. **Sign in.** Call `list_apps`. If a sign-in is needed, the person signs in on the page that Grok opens.. A new person can create an account on the same page.
4. **Go through the plan in order.** `add_app`, `turn_on_relay` and `create_ad_link` change their account, so get their agreement first.
5. **Install.** Call `get_install_prompt` for this app and framework and make the changes it lists. Show the person what changed. Without the project, call it with `for_whom` “developer” and give them the message. Leave other attribution SDKs in place.
6. **Check.** Build the app, let them open it once, then call `check_setup`. Continue when the step worked. Otherwise fix the cause that it names.
7. **Finish.** List what works and what they still have to do, with its link. Installs count once the update is live in the store.

Passwords, keys, tokens and .p8 files are entered only on motionmedia.ai. Don’t ask for one, and don’t read one from the project into the chat.
