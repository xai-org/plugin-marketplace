---
name: hermoso
description: >-
  Make image and video ads, research competitor ads, and post or schedule to the
  user's own social and ad accounts through the Hermoso MCP server. Use when the user
  asks to use Hermoso, mentions hermoso.ai, or asks Hermoso for ads, competitor ads,
  a post or a campaign.
---

# Hermoso

The `hermoso` MCP server bundled with this plugin acts as the signed-in Hermoso user.

## Start

1. Call `hermoso_capabilities` (free) to learn the tools, model ids and exact credit costs.
2. If a tool says the user is not signed in, ask them to finish the host's sign-in.
   Never ask them to paste a key or password into chat.
3. If a tool you need is not in the list, call `find_tools` and then `call_tool`.

## Independent areas

Research, creation, publishing and ads management each work on their own. Never tell the
user to start somewhere else first.

| Intent | Tools |
| --- | --- |
| Competitor and ad research | `find_competitors`, `pull_competitor_ads`, `research_ads`, `competitor_teardown` |
| The brand | `get_brand`, `draft_brand` (from a website, a description or a social handle) |
| A finished ad | `plan_ad`, then `render_ad` |
| A single image or clip | `generate_image`, `generate_video` |
| A file the user already has | `upload_file` turns it into a URL the other tools accept |
| Posting and scheduling | `schedule_post` and the `post_to_*` tools for connected channels |

Renders run in the background: poll `get_job` until it is done, then give the user the
link to each finished file.

## Before you act

- Show the exact post, caption, media and account before anything publishes, and publish
  only after the user approves it.
- Spending, activating a campaign and deleting are confirm-gated. Ask first, and say what
  will happen. New ads are created paused.
- Each reply states the credits it used. If the balance is too low, say so plainly.
