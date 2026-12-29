---
name: getting-started
description: Welcomes a new Descript user, checks the connection, offers three starting prompts, and gets them to a first result on their own recording. Use right after the plugin is installed, or when someone asks how to start with Descript or what it can do.
---

# Get started with Descript

Runs when someone sets up the Descript plugin or asks what it can do. A first session works when the user sees a real result on their own recording, so that stays the goal. But someone using Descript through this plugin for the first time doesn't know what they can ask for, and nobody asks for a feature they've never heard of. So open with a short overview they can scan in a few seconds, then go straight to a first result. The overview should make them want to try things. It shouldn't read like documentation.

If the user has already asked for something specific, like "cut this into clips," go straight to the skill or tool that fits it.

## Set-up

Call `get_drive_info` before you write anything. If it fails because the user isn't signed in, tell them to turn on the Descript connector in their chat app's settings and sign in, then try again. Once it works, and only then, say in one line that Descript is connected and name the drive.

Then call `list_projects` with `created_by: "me"`, sorted by `last_viewed_at`, with a `limit` of 5. If it returns projects, the user already knows the Descript app, which changes the first three steps below. They may still be new to using it from chat, so they still get the full overview in step 1. Call `get_project` on the most recent one to see what's in it: each media file's type and length, its compositions, and whether it's been published. If it has no audio or video yet, treat the user as new. Fonts and images on their own don't count.

## Workflow

1. Write one message in the user's language. Open with two sentences on how it works: they describe what they want in plain words, and Underlord, the AI editor built into Descript, makes the edit. The result is a Descript project they can open any time and fine-tune in the full Descript editor. If the user already has projects, use one sentence instead, saying that Underlord can now work on the projects they already have, straight from this chat.

   Then give a short overview of what they can ask for, built from the Descript tools and skills available in this session. Group them into a few bulleted lines, and only include what those tools can actually do.

2. Offer three starting prompts as a numbered list, translated if needed. If the user already has a project with audio or video, base the first starting prompt on it and name the project. The project name, its compositions, and their lengths are usually enough. If they don't tell you what the project is, you can ask Underlord with `prompt_project_agent` to describe it without changing anything. That runs Underlord and takes longer than the other calls, so use it only when you need to. Make the second "Have Underlord review it and suggest what to do with it," and for the third pick one from the list below that fits the media and doesn't repeat the first. Otherwise, these three are common ways of getting started:
   1. Transcribe and clean up my recording: remove the filler words, long pauses, and retakes
   2. Cut my video into captioned clips for TikTok, Reels, or Shorts
   3. Edit my footage into a 30-second video with captions and music
3. Ask them to reply with a number. If they picked a starting prompt on their own project, use that project. Otherwise, ask for the recording they want to work on. A link or the Descript upload panel works best.
   - A link (Google Drive, Dropbox, or a direct link), passed to `import_media`.
   - The upload panel, which `open_descript` opens in the chat app. Descript can't reach files that only exist on your side (like `/mnt/data/...`), but if you can read the file yourself, you can upload it with `import_media` instead.
   - If no panel appears, ask for a link in the same message, or for them to import the file in Descript and tell you the project's name.
   - If the recording is already in Descript, find it with `list_projects` sorted by `last_viewed_at`, and confirm the project with them.
   - If they don't have a recording on hand, they can describe a video instead, like an explainer from a script or an animated story, and Underlord creates the script, music, b-roll, and visuals. Give `prompt_project_agent` a `project_name` in the next step, which starts a new project.
4. Start on their answer with the skill or tool whose description fits it best, on the project you just imported or found. If none fits, give the request to Underlord with `prompt_project_agent`. For the review starting prompt, ask Underlord with `prompt_project_agent` to look through the project and suggest three things to do with it, without changing anything, then pass its ideas to the user to pick from.
5. When the first result is ready, say what changed and suggest one or two small follow-ups that build on it. Take at least one from a different group in the overview than the first result, so they see a second kind of thing the plugin does: after a cleanup, offer captioned clips; after clips, offer translated subtitles or a share link. Send the one they pick to Underlord on the same project and `conversation_id`. One small change by chat is what shows them how editing in Descript works, so keep the celebration short and let them carry on from there.
6. After their second result, mention in one line one of the things people rarely discover by themselves: running the same edit across a folder of recordings, or exporting the timeline to the editor they usually use. Pick the one that fits what they're doing, and bring it up only once.

## If something goes wrong

- The upload fails: ask the user to share a link to the file instead, or to upload it in the Descript app.
- The result isn't what they wanted: send the change to Underlord with `prompt_project_agent` on the same project and `conversation_id`.
