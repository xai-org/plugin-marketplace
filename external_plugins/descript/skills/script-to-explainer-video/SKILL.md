---
name: script-to-explainer-video
description: Makes a narrated explainer, promo, or product demo from a script, a topic, or a voiceover recording, with no footage needed. Uses an AI voice or the user's narration, with layouts, b-roll, and an optional AI avatar. Use when someone wants a video from a script or idea, or a faceless or avatar video.
---

# Turn a script into a video

Makes a narrated video from a voiceover recording, a script, or just a topic, with an avatar presenter if the user wants one.

## Set-up

A voiceover recording, a script, and a bare topic each make a different video, so first work out which one the user has. The request, the conversation, or the project usually tells you most of it. Pass that to Underlord and let it decide the rest. The user can change anything once they see the result. Ask only for a script, a topic, or a voiceover recording, if they gave none.

Worth understanding:

- What they're starting from, because each is handled differently. A voiceover recording is the narration. A script is read word for word by an AI voice, so paste it in full.
- What kind of video it is and who it's for, such as an explainer, a promo, or a product demo, because that sets the tone and the visuals. The script usually shows it.
- Whether they want an avatar presenter.
- Any brand, logo, or layout pack the user wants to use. Otherwise, Underlord designs its scene layouts based on a design direction to fit the content.

If the user has media to include, like a recording, images, or a logo, bring it in first. Use `search_drive` or `list_projects`, and say which project you used. Import anything new with `import_media`, or call `open_descript` if you can't read the file. With nothing to import, give `prompt_project_agent` a `project_name` in the hand-off, and it starts a new project.

## Workflow

1. Hand off to Underlord, Descript's AI editor, with `prompt_project_agent` on the project, or with a `project_name` if there isn't one yet. In your own words, ask it to use its "Generate video with voiceover" skill if it has one, and describe the result the user is after: a finished narrated video with scene layouts and b-roll that follow the script. Pass what you know from the list above. Say it should use its judgment for anything you didn't cover and finish in one run, without stopping between phases.
2. Wait with `wait_for_job`. If Underlord stops to ask something, answer from what you know or tell it to use its judgment, and bring the user in only when it can't go on without them. Reply with `prompt_project_agent` on the same project and `conversation_id`, and repeat the earlier context, because the conversation may not carry over.

## Finish

Say where the narration came from and whether Underlord wrote any of the script. Send any change the user wants to Underlord with `prompt_project_agent` on the same project and `conversation_id`. Then offer to:

- Translate and dub it into other languages.
- Cut it into short clips with create-clips.
- Share it with publish-project.
