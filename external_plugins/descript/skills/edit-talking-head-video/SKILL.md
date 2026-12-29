---
name: edit-talking-head-video
description: Turns a raw talking-head recording, like a vlog, tutorial, or course lesson, into a finished video. Removes retakes and filler words, tightens the pacing, and adds layouts, lower-thirds, and b-roll from the user or stock footage. Use when someone says "edit my vlog" or "clean up this video of me talking."
---

# Edit talking-head video

Edits a recording of one person talking to the camera into a finished video.

## Set-up

The same raw take can become a brisk vlog or a patient lesson, so it's worth understanding what the user is making before you start. The request, the conversation, or the project usually tells you most of it. Pass that to Underlord and let it decide the rest. The user can change anything once they see the result. Ask the user only for the recording, when none was shared and you can't find one in Descript.

Worth understanding:

- What the video is for, such as a vlog, a tutorial, or a course lesson, because that sets how tight the pacing should be.
- Which file is the main take, and which are b-roll, images, or music. If the user shared none of those, tell Underlord, and it fills any empty b-roll placeholders with stock footage.
- The speaker's name, because the lower-third shows it. The user may have given it, or the speaker may say it in the recording. Without a name, the lower-third is better left out.
- Anything they want kept or cut, because which take to keep can be a judgment call.
- Any brand, logo, or layout pack the user wants to use. Otherwise, Underlord designs its scene layouts based on a design direction to fit the content.

Find the recording. Use `search_drive` or `list_projects`, and say which project you used. Import anything new with `import_media`, or call `open_descript` if you can't read the file.

## Workflow

1. Hand off to Underlord, Descript's AI editor, with `prompt_project_agent` on the project. One request is quicker than a chain of single-step tools, because each of those is a separate job to start and wait for. In your own words, ask it to use its "Edit talking-head video" skill if it has one, and describe the result the user is after: a finished video with retakes and filler words removed, tighter pacing, scene layouts, a lower-third when there's a name for the speaker, cleaner audio, and the user's b-roll or stock footage in any empty placeholders. Pass what you know from the list above. Say it should use its judgment for anything you didn't cover and finish in one run, without stopping between phases.
2. Wait with `wait_for_job`. If Underlord stops to ask something, answer from what you know or tell it to use its judgment, and bring the user in only when it can't go on without them. Reply with `prompt_project_agent` on the same project and `conversation_id`, and repeat the earlier context, because the conversation may not carry over.

## Finish

Say what was cut and what was added. Send any change the user wants to Underlord with `prompt_project_agent` on the same project and `conversation_id`. Then offer to:

- Cut it into short clips with create-clips.
- Share it with publish-project, which can also export a timeline for another editor.
