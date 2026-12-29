---
name: edit-podcast-recording
description: Turns a raw podcast or interview into a finished episode. Removes filler words, retakes, and pre-show chatter, and adds the user's intro, outro, or music. Video shows also get speaker cuts and lower-thirds. Use when someone says "edit my podcast" or has a raw conversation to clean up.
---

# Edit podcast recording

Edits a podcast or interview, audio or video, into a finished episode.

## Set-up

Use this skill to turn a raw podcast recording into an edited episode. Check what's already in the chat or Descript: audio or video, one track or separate tracks, and anything the user wants cut or kept. Give Underlord that context and let it make the routine editing decisions.

It's worth understanding:

- Whether it's a video show or audio only. Shot switching, scene layouts, and lower-thirds need a picture, so an audio-only show gets the clean-up and the audio polish.
- How it was recorded. Separate camera or mic files for each person go into one project in a single `import_media` call, and Underlord lines them up into one sequence so they stay in sync.
- Who is speaking, because lower-thirds and speaker labels use the names.
- Whether there's an intro, an outro, or music to add.

Find the recording. Use `search_drive` if the user names it, or else this conversation's project or the latest one from `list_projects` (`sort: "last_viewed_at"`). Say which you used. Import anything new with `import_media`, or call `open_descript` if you can't read the file.

## Workflow

1. Hand off to Underlord, Descript's AI editor, with `prompt_project_agent` on the project. One request is quicker than a chain of single-step tools, because each of those is a separate job to start and wait for. In your own words, ask it to use its "Edit podcast recording" skill if it has one, and describe the result the user is after: a finished episode with retakes, filler words, and pre-show chatter removed and the audio cleaned up, plus, for a video show, the shot on whoever is talking, scene layouts, and a lower-third for each speaker. Pass what you know from the list above. Say it should use its judgment for anything you didn't cover and finish in one run, without stopping between phases.
2. Wait with `wait_for_job`. If Underlord stops to ask something, answer from what you know or tell it to use its judgment, and bring the user in only when it can't go on without them. Reply with `prompt_project_agent` on the same project and `conversation_id`, and repeat the earlier context, because the conversation may not carry over.

## Finish

Say what was cut, what was added, and how the episode's length changed if Underlord reports it. Send any change the user wants to Underlord with `prompt_project_agent` on the same project and `conversation_id`. Then offer to:

- Cut it into short clips or audiograms with create-clips.
- Get the transcript with export-transcript.
- Share it with publish-project, which can also export a timeline for another editor.
