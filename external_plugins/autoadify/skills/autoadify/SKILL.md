---
name: autoadify
description: >-
  Plan, write, schedule and publish social media posts through the Autoadify MCP
  server: Instagram, Facebook, TikTok, LinkedIn, X, YouTube, Threads and Bluesky,
  posts about products from the user's connected store, the Autoadify media
  library, and AI image and video generation. Use whenever "Autoadify", scheduling
  or publishing social posts, a social media calendar, or posting about store
  products comes up.
---

# Autoadify

The `autoadify` MCP server acts as the signed-in Autoadify user. It publishes to
the social accounts they connected in Autoadify.

## Before you act

1. **Start with `list_channels`.** It returns each channel's id and posting rules
   (media required, max images, text length, required fields such as
   `tiktok.privacyLevel` or `reddit.subreddit`). Never guess channel ids.
2. **Publishing is public and can't be undone from here.** Confirm the text,
   channels and time with the user before `create_post` without `draft: true`.
   When the user hasn't clearly approved publishing, create a draft
   (`draft: true`) for them to review in Autoadify.
3. **Generation costs credits.** Call `list_ai_models` and tell the user the cost
   before `generate_image` or `generate_video`.
4. **Times are ISO 8601.** Ask for or confirm the user's time zone before
   scheduling.

## Choosing a tool

| You want to | Use |
|---|---|
| See connected accounts and their rules | `list_channels` |
| Post, schedule or save a draft | `create_post` (per-platform text with `contentByPlatform`) |
| See or change what's scheduled | `list_posts`, `get_post`, `update_post`, `delete_post` |
| Post about store products | `list_products` (`postable: true` for in-stock items with a photo), `get_product` |
| Use an image or video from a link | `import_media`, then its id in `mediaIds` |
| Upload a local file | `create_media_upload`, PUT the file, `complete_media_upload` |
| Make an image or video | `list_ai_models`, `generate_image` / `generate_video`, poll `get_generation` |

A channel with status `needs_reconnect` will fail until the user reconnects it in
Autoadify. A refused post (content policy) is marked failed with the reason.
