---
name: openclips
description: Generate video ads, images, audio, and multi-model creative assets or inspect brand kits, live model pricing, and creative libraries through the hosted OpenClips MCP connector when the user asks to use OpenClips.
---

# OpenClips

Use the hosted OpenClips MCP tools to discover live models, quote exact credit
prices, manage brand kits and creative assets, and generate launch-ready video,
image, and audio creatives.

## Connect and discover

Call `list_my_workspaces` to confirm the active workspace connection. If
authentication is required, direct the user to connect their OpenClips account
through the host's OAuth 2.1 flow. Never ask the user to paste credentials or
API keys into chat.

Use `marketplace_models` to discover available live video, image, audio, and 3D
models rather than guessing model IDs or hardcoding prices. Use `list_brands`,
`list_products`, `list_avatars`, and `list_creatives` when the user wants to
reuse existing brand rules, product assets, characters, or library renders.

## Quote before paid generation

Always call `preview_cost` (or inspect live model pricing) and show the user
the exact upfront credit price before starting any paid generation, unless the
user explicitly approved the spend in the current turn.

## Generate and track creatives

Choose the matching workflow tool exposed by the connected OpenClips server
(for example `generate_listing_set` for multi-asset product sets or the active
video, image, and audio generation tools listed by the server schema). Respect
the user's requested aspect ratio, duration, and brand constraints.

Poll creative status cleanly with `get_creative` until a terminal state is
reached. Never fabricate asset IDs, render status, or download URLs. Report
terminal failures clearly (failed generations automatically refund credits on
OpenClips). For plan, credit, or account billing pages, direct the user to
`https://openclips.ai/pricing`.
