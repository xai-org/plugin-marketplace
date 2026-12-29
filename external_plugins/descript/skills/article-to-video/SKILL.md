---
name: article-to-video
description: Turns a blog post, article, newsletter, or press release into a short narrated video. Writes a new script from the piece, voices it with AI, and adds scene layouts, b-roll, and captions. Use when someone wants a video from a blog post or article, or wants to share written content as a video on YouTube, LinkedIn, or social media.
---

# Turn an article into a video

## Set-up

Use this skill when the user wants to turn an article into a short video. Use the article and any context already in the chat or project to identify what the video needs to keep. It's worth understanding:

- The article itself. Read it, along with anything the user shared about their brand or audience, because the video keeps its main points and the author's voice.
- Which points matter most to them.
- Whether they want an AI voice to narrate, an avatar presenter, or both.
- Any brand, logo, or layout pack the user wants to use. Otherwise, Underlord designs its scene layouts based on a design direction to fit the content.

If the user has images, a logo, or b-roll to include, import them with `import_media`. With nothing to import, give `prompt_project_agent` a `project_name` in the hand-off, and it starts a new project.

## Workflow

1. Hand off to Underlord, Descript's AI editor, with `prompt_project_agent` on the project, or with a `project_name` if there isn't one yet. In your own words, ask it to use its "Generate video with voiceover" skill if it has one, and describe the result the user is after: a short narrated video with scene layouts, b-roll, and captions, from a script Underlord writes from the article and an AI voice reads. Paste the article's full text and its link, and ask it to keep the main points and the author's voice. Say it should use its judgment for anything you didn't cover and finish in one run, without stopping between phases.
2. Wait with `wait_for_job`. If Underlord stops to ask something, answer from what you know or tell it to use its judgment, and bring the user in only when it can't go on without them. Reply with `prompt_project_agent` on the same project and `conversation_id`, and repeat the earlier context, because the conversation may not carry over.

## Finish

Say which of the article's points made it into the script. Send any change the user wants to Underlord with `prompt_project_agent` on the same project and `conversation_id`. Then offer to:

- Translate it with translate-subtitles-audio.
- Share it with publish-project.
