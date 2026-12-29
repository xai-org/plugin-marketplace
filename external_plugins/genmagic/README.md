# GenMagic for Grok Build

Your agent makes the images, video clips, voices and music your project needs, through GenMagic's hosted
[MCP server](https://genmagic.co/grok-build). It names the price of each before it starts.

## Install

Open `/plugins` in Grok Build, find **GenMagic** and install it. Then ask for your GenMagic balance: your browser opens,
you sign in or create an account, and choose **Allow**. There is no API key to copy, and none in this plugin.

Try: "Use GenMagic to make a wide hero picture for this landing page. Tell me the price first, then save it in public/."

## What is in it

- One hosted MCP connection (`.mcp.json`).
- One skill (`skills/genmagic/SKILL.md`) that tells the agent when to use which tool, and to say the price first.

It has no scripts, no hooks, no local programs and installs no dependencies.

## Network and permissions

- `https://genmagic.co/api/mcp/connect`: the hosted tools, over Streamable HTTP.
- `https://genmagic.co`: sign-in (OAuth 2.1 with PKCE), the links the tools give you to add your own pictures or credit,
  and the files they make.
- Prompts, and pictures you choose to add, go to GenMagic to make the media.
- Each call carries the header `X-GenMagic-Client: grok-build-plugin/1.0.0`, which names this plugin and nothing about you.

The plugin reads no files, secrets or environment variables. Grok Build keeps the sign-in. Making something is paid from
your GenMagic balance, at the price shown first; a result that fails is not charged. You can end the connection on your
GenMagic account page.

## Checked in Grok Build

Installed and read in `grok` 2.0.31 on macOS on 29 December 2026: the plugin validates, its server is reached and asks for
sign-in.

## Owner and license

Made by GenMagic, a product of O-mega Enterprise, Inc. Contact: hello@genmagic.co. These files are MIT licensed. The hosted
service has its own [terms](https://genmagic.co/legal/terms) and [privacy policy](https://genmagic.co/legal/privacy).
