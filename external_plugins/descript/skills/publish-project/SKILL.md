---
name: publish-project
description: Publishes a finished Descript project as a share link and a downloadable file, or exports the timeline to Premiere Pro, DaVinci Resolve, Final Cut Pro, Pro Tools, or another editor. Use when someone wants to share, download, or export a finished video, or keep editing in another app.
---

# Publish a project

Use this to share a finished video or audio file, or to move the edit into another editor. If the user only wants a link that already exists, get it from `get_project` instead.

A timeline export holds the edit and no media. The other editor also needs the original recordings, the same files that were imported into Descript, and relinks them to the timeline in their app. Say this before you export, so the user can send those files along with the timeline. If they no longer have the originals, a timeline export made in the Descript app can include the media.

## Set-up

Find the project with `search_drive` or `list_projects`, and say which project you used.

Then call `get_project` to see its compositions and any share links it already has. If the user didn't say which composition, use the one made or edited in this conversation, or the only one with content. Clips and translations each have their own composition, so when the user asks for all of them, handle each one. Ask only when several compositions fit and nothing points to one.

## Workflow

Follow the branch that matches what the user asked for.

### Share or download

1. Publish straight away when the composition has no share link yet, or when the user asked to update the one it has. They've already asked, so a second confirmation adds nothing.
2. If the composition has a share link from before this conversation and the user didn't mention updating it, tell them that publishing replaces what's at that link, and confirm once. People who already have the link would see the new version, which the user may not expect.
3. Call `publish_project`, then wait for it with `wait_for_job`. If the user said who should see the video, pass the matching `access_level`: `public`, `unlisted`, `drive`, or `private`. Otherwise a first publish uses the drive's default.

### Keep editing in another app

1. Call `export_timeline` with the format for their editor: `premiere`, `davinci_resolve`, `fcp` (Final Cut Pro), `sesx` (Audition), `aaf` (Pro Tools or Logic), or `edl` (Reaper and others). If they didn't say which editor, ask, because the format depends on it.
2. Wait for it with `wait_for_job`.

## Finish

- After publishing, give the user the `share_url` and `download_url` exactly as they come back, name the project and composition you published, and say who can see the link. `get_project` lists each publish's `access_level`.
- After a timeline export, give the user the `download_url`. Tell them the link expires soon, and remind them to send the original media files with it.
