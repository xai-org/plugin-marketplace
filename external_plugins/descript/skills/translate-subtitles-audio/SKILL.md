---
name: translate-subtitles-audio
description: Translates a video into other languages as captions, an SRT file, or AI-dubbed audio with a voice for each speaker. Each language gets its own version. Use when someone says "dub this in Spanish," "add French subtitles," or "make a Spanish version."
---

# Translate and dub a video

Translates a video into other languages as captions, subtitles, or dubbed audio. Each language gets its own composition.

## Set-up

A translation request often leaves out who will watch and how, so a few things are worth understanding before you start. The request, the conversation, or the project usually tells you most of it. Pass that to Underlord and let it decide the rest. The user can change anything once they see the result. Ask the user only, in one question, for the target languages, when they named none, and the video, when none was shared and you can't find one in Descript.

It helps to know:

- Which languages, and for which audience.
- Captions burned into the video or a subtitle file (SRT) loaded next to the video. export-transcript makes the file afterward.
- Whether the video already has captions, which the project shows. Those are translated in place.

Find the recording. Use `search_drive` or `list_projects`, and say which project you used. Import anything new with `import_media`, or call `open_descript` if you can't read the file.

## Workflow

1. Hand off to Underlord, Descript's AI editor, with `prompt_project_agent` on the project. In your own words, ask it to use its "Translate and dub" skill if it has one, and describe the result the user is after: a separate composition for each language, named after the language, with the script and captions translated and the original left as it was. Pass what you know from the list above. Say it should use its judgment for anything you didn't cover and finish in one run, without stopping between phases.
2. Wait with `wait_for_job`. If Underlord stops to ask something, answer from what you know or tell it to use its judgment, and bring the user in only when it can't go on without them. Reply with `prompt_project_agent` on the same project and `conversation_id`, and repeat the earlier context, because the conversation may not carry over.

## Finish

Name each language's composition. Send any change the user wants to Underlord with `prompt_project_agent` on the same project and `conversation_id`. Then offer to:

- Make subtitle files: run export-transcript with `format: "srt"` on each language's composition.
- Publish: run publish-project once for each language's composition.
- Dub it with a matching voice for each speaker, if this version was captions only.
