# MotionMedia plugin for Grok Build

Connect Grok Build to [MotionMedia](https://motionmedia.ai). It shows app teams which ads, creators and links bring installs, trials and paying customers.

- **Set up.** Plan the setup, add the Relay SDK to an Expo, React Native, Flutter, Swift or Android project, make ad links, and check what is missing.
- **Ask.** Installs, net proceeds, trials, renewals, refunds and ad spend for the apps you have access to.
- **Analyze.** Compare periods, rank campaigns, forecast revenue and plan A/B tests, with a likely range for each estimate.

## What is in it

One hosted MCP server and two skills, `setup` and `growth-review`. No hooks, scripts or binaries.

## Sign in

Planning, documentation and test planning work without an account. Your own reports and changes need one. Grok opens the MotionMedia sign-in in your browser. Never paste a password or key into the chat.

## Network endpoints

- `https://motionmedia.ai/mcp/plugin`: the MCP server (streamable HTTP)
- `https://motionmedia.ai/oauth/authorize`, `/oauth/token` and `/oauth/register`: sign-in with OAuth 2.1 and PKCE

## Credentials and access

A MotionMedia account. The plugin holds no key. Access follows your role in the workspace. It can add an app, turn on Relay and make ad links. It can't change ads or budgets, show billing keys, manage a team or delete anything. Disconnect it at any time at `https://motionmedia.ai/app/ai`.

## License

Proprietary. Use of the hosted server follows the [terms](https://motionmedia.ai/terms) and the [privacy policy](https://motionmedia.ai/privacy).
