---
name: create-clips
description: Clips the best moments of a long podcast, interview, or livestream into captioned TikToks, Reels, and YouTube Shorts, or audiograms for audio-only podcasts. Use when someone says "clip this episode" or "make Shorts from this."
---

# Create clips

Each clip is saved as its own composition, a separate timeline inside the same project.

## Set-up

Pass what you learn to Underlord and leave the rest to its judgment:

- Any moments, topics, or speakers they care about, because Underlord otherwise picks whatever stands alone best. Picks from find-highlights go in with their timestamps and first and last lines, to be cut exactly.
- Whether the recording has video, which the project shows. An audio-only one becomes audiograms, with stock images or the show's artwork at the key moments.
- Any brand, logo, or layout pack the user wants to use. Otherwise, Underlord designs its scene layouts based on a design direction to fit the content.

Find the recording. Use `search_drive` if the user names it, or else this conversation's project or the latest one from `list_projects` (`sort: "last_viewed_at"`). Say which you used. Import anything new with `import_media`, or call `open_descript` if you can't read the file.

## Workflow

1. Hand off to Underlord, Descript's AI editor, with `prompt_project_agent` on the project. In your own words, ask it to use its "Create clips" skill if it has one, and describe the result the user is after: short captioned clips, each its own composition, that open on a hook and make sense to someone who hasn't seen the rest. Pass what you know from the list above. Say it should use its judgment for anything you didn't cover and finish in one run, without stopping between phases.
2. Wait with `wait_for_job`. If Underlord stops to ask something, answer from what you know or tell it to use its judgment, and bring the user in only when it can't go on without them. Reply with `prompt_project_agent` on the same project and `conversation_id`, and repeat the earlier context, because the conversation may not carry over.

## Finish

List the clips Underlord made, with what each one is about. Send any change the user wants to Underlord with `prompt_project_agent` on the same project and `conversation_id`. Then offer to:

- Publish the clips. Each clip is its own composition, so run publish-project once per clip with that clip's `composition_id`.
- Make more clips, or versions for other platforms.
- Translate clips into other languages for reach.
