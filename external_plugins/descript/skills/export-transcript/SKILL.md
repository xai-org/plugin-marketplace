---
name: export-transcript
description: Transcribes a meeting, lecture, interview, podcast, or video into plain text, Markdown, or an SRT subtitle file, with speaker names and timecodes if wanted. Works from a link, an upload, or a Descript project. Use when someone says "transcribe this" or wants a transcript or subtitles.
---

# Transcribe a recording or export its transcript

Use this when the user wants the transcript itself.

## Set-up

Get the recording into Descript, if it isn't there yet.

- If it's already in a project, find it with `search_drive` or `list_projects`, and say which project you used. If it has more than one composition, ask which one. Use the project as it is, because transcribing it again re-imports it.
- If it's new and you have `transcribe_audio_video`, use that. It makes a project from a link or file, and once `wait_for_job` finishes, it gives you the arguments for `export_transcript`.
- Otherwise import it with `import_media` and `add_compositions`. If you have no link and can't read the file, call `open_descript` so the user can upload it from the chat app.

If the user names the spoken language and the tool's `language` option lists it, pass it. If it isn't listed, leave `language` out so Descript detects it, and tell the user you couldn't set the language, so the transcript is worth a quick check.

## Workflow

1. Call `export_transcript`. Use `srt` for subtitles and `txt` or `markdown` for reading. Add speaker names, markers, or timecodes only if the user asks for them.
2. Give the user the full text. They asked for the transcript itself, so a shortened or summarized version is the wrong deliverable.

## Finish

Offer a next step: notes or minutes written here from the transcript, the best moments with find-highlights, or clips with create-clips.
