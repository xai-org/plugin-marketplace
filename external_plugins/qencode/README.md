# Qencode plugin for Grok Build

Connect Grok Build to [Qencode](https://qencode.com), the video transcoding,
storage and live streaming platform. Transcode to MP4, HLS and DASH, analyze and
transcribe video, check jobs, manage Media Storage buckets and run live streams
through the hosted Qencode MCP server.

## Installation

In Grok Build, open `/plugin`, search for **Qencode**, and install.

On first connection, Grok opens the Qencode sign-in in your browser. Sign in to
your [Qencode portal](https://portal.qencode.com) account, pick the project Grok
should use, and approve access. No API key is needed and nothing should be
pasted into chat.

## What you get

- **MCP server** `qencode` at `https://mcp.qencode.com/mcp` (Streamable HTTP,
  OAuth 2.1).
- **Skill** `qencode`: how to use the tools well (read the recipe before
  composing a job, never invent URLs or tokens, temporary output unless a
  destination is given, confirm before writing storage or stopping a stream).

### Tools

| Area | Tools |
|---|---|
| Transcoding | `transcode_video`, `start_encode2_raw` |
| Jobs and results | `list_jobs`, `get_job_status`, `get_job_status_detailed`, `fetch_job_result`, `open_player`, `refresh_jobs` |
| Knowledge base | `search_qencode_docs`, `fetch_qencode_doc` |
| Media Storage | `list_buckets`, `create_bucket`, `list_objects`, `get_download_url`, `download_url_to_bucket` |
| Live streaming | `list_live_projects`, `get_live_project`, `create_live_project`, `list_live_streams`, `get_live_stream`, `create_live_stream`, `update_live_stream`, `start_live_stream`, `stop_live_stream`, `delete_live_stream`, `get_live_stream_key`, `add_playback_id`, `remove_playback_id`, `add_simulcast_target`, `remove_simulcast_target`, `get_live_stream_health` |

Every tool carries MCP annotations (`readOnlyHint`, `destructiveHint`,
`idempotentHint`, `openWorldHint`), so Grok can tell a status check from a job
submission or a stream stop before calling it.

The server also exposes recipes and reference docs as `qencode://` resources and
40 prompts (HLS/DASH ladders, AV1, thumbnails, transcription, DRM, and others).

## Example prompts

- "Transcode https://example.com/input.mp4 to an HLS ladder at 1080p, 720p and 480p."
- "Transcribe this video and show me the transcript."
- "What's the status of job 5f2c…?"
- "List my Qencode buckets and save the 720p MP4 output to the `media` bucket."
- "Create a live stream for tonight's event and give me the RTMP key for OBS."

## Authentication and network

The plugin connects only to Qencode hosts. Authentication is OAuth 2.1
authorization code with PKCE and dynamic client registration; Grok handles the
flow and stores the tokens.

Network endpoints:

- `https://mcp.qencode.com/mcp`: hosted MCP (Streamable HTTP)
- `https://mcp.qencode.com/.well-known/oauth-protected-resource`: resource metadata
- `https://auth.qencode.com/.well-known/oauth-authorization-server`: authorization server metadata
- `https://auth.qencode.com/oauth/register`, `/oauth/authorize`, `/oauth/token`, `/oauth/revoke`: OAuth 2.1 + DCR
- `https://portal.qencode.com`: human sign-in, project choice and consent during authorization
- Signed storage and output URLs returned by tools: only for media the user asked to move or view

Credentials: a Qencode portal account with at least one project. Scopes are
`openid`, `profile`, `email`, `offline_access`, `transcoding:read` and
`transcoding:write`; Media Storage and live streaming use the same sign-in.
Qencode API keys stay in the portal and are never sent to Grok. The plugin has
no scripts, hooks or local executables, and requests no filesystem or shell
access.

Transcoding, storage and live streaming are billed to the connected Qencode
account under its plan.

## Ownership and license

Maintained by Qencode ([GitHub organization](https://github.com/Qencode-Corp),
server source at [Qencode-Corp/mcp](https://github.com/Qencode-Corp/mcp)). Setup
guide: https://docs.qencode.com/tutorials/mcp/set-up-guide/. Plugin files are
MIT licensed; use of the hosted service is governed by the
[Qencode terms](https://qencode.com/terms-of-service/) and
[privacy policy](https://qencode.com/privacy-policy/).
