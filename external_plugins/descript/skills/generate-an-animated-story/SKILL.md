---
name: generate-an-animated-story
description: Makes an animated video from a story idea, like a movie-style trailer or an illustrated kids' story, without any footage. Underlord generates the characters, scenes, and an optional voiceover, and checks the look with the user first. Use when someone wants an animated story, a cartoon, or an AI trailer.
---

# Generate an animated story

Turns a story idea into an animated video with several scenes. Underlord, Descript's AI editor, generates every image and clip, plus any voiceover, avatar, or music.

## Set-up

Underlord generates every scene from what you tell it, so pass on everything the request says about the story. Ask the user only for the story itself, if they didn't give one. Underlord checks the style, the characters, and the first frames with the user before it makes any clips, so anything left open gets decided then.

- The story: who's in it, what happens, and how it ends. Pass a script or outline in full.
- The mood and the audience. A trailer and a bedtime story need different pictures and a different voice.
- Whether they want a narrator. Underlord checks in before it makes the voiceover, so the user can still say no.
- Whether they want music or sound effects. Underlord can generate both to fit the story, or use stock tracks.
- A style they have in mind, or files to build from, like storyboard images, photos, or a logo. Without one, Underlord suggests a style and shows a sample.
- How long it should be and where it will be shown.

If the user has files to build from, bring them in. Use `search_drive` or `list_projects`, and say which project you used. Import anything new with `import_media`, or call `open_descript` if you can't read the file. With nothing to import, give `prompt_project_agent` a `project_name` in the hand-off, and it starts a new project.

## Workflow

1. Hand off to Underlord with `prompt_project_agent` on the project, or with a `project_name` if there isn't one yet. Ask it to use its "Generate an animated story" skill if it has one, and write the rest of the prompt as a brief built from the list above: the story, the mood and audience, the narrator, the music and sound effects, the style, and the length and platform, each in the user's words where you have them. Say which ones the user left open, so Underlord proposes those instead of guessing silently. Ask it to check in on the style, the characters, and the first frame of each scene before it generates the clips, because changes cost less before the clips exist.
2. Tell the user in one line what you started and what you left to Underlord, and that Underlord will check in a few times before the video is done.
3. Wait with `wait_for_job`. Each check-in ends a job.
4. At each check-in, pass on what Underlord shows and asks, with the project link so the user can see the images in Descript. Send their reply with `prompt_project_agent` on the same project and `conversation_id`, and restate what they've approved so far, because the conversation may not carry over.
5. Repeat steps 3 and 4 until the clips, and any voiceover, avatar, or music, are done.

## Finish

Pass on any next steps Underlord suggests. Then offer to:

- Add captions, or change the music.
- Add a scene, restyle the animation, or regenerate a character.
- Share it with publish-project.
