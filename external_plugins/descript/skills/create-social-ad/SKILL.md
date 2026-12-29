---
name: create-social-ad
description: Makes a 15 to 60 second ad or promo for Reels, TikTok, Shorts, or LinkedIn from the user's own footage, product shots, or testimonials. Writes the hook and on-screen text, then cuts the ad. Use when someone has footage and wants an ad, promo, or UGC-style video.
---

# Create a social ad

Makes a short ad from footage, photos, or a screen recording the user already has. You write the brief and the words on screen, and Underlord, Descript's AI editor, cuts the ad in one job.

## Set-up

An ad needs a brief, and you're the one who can write it. You can read the conversation, attached files, a product page or brand guide the user shared, and what's said in the footage, while Underlord sees only the project. Ask the user only for the source media, when none was shared and you can't find any in Descript. Whatever else is missing, write the brief without it and let Underlord decide.

Worth understanding:

- What's being sold and who it's for, because the hook is written for that viewer. File and project names and the speech in the footage often say.
- Where the ad will run, because that sets the shape and the length. "Instagram" on its own usually means Reels.
- What the viewer should do next, because the ad ends on it. When the user gave no call to action, a plain one that fits is safer than an invented offer.
- Prices, offers, and claims. Use only the ones the user gave, word for word, since an invented price in an ad does more harm than a missing one.
- Lines or shots that have to be in it.
- Whether they want an AI voiceover.
- Any brand, logo, or layout pack the user wants to use. Otherwise, Underlord designs its scene layouts based on a design direction to fit the content.

Find the media. Use `search_drive` or `list_projects`, and say which project you used. For "the product footage in my drive," search by the product's name. Import anything new with `import_media`, or call `open_descript` if you can't read the file.

If the source has speech, read it with `export_transcript` (`markdown`, `timecodes: { on_paragraphs: true }`) so the plan can quote real lines.

## Workflow

1. Write the plan: a hook for the first two seconds, a few beats, and the closing call to action. For each beat, give the exact on-screen text and the source moment (with timestamps) or file it uses. Footage without speech has no transcript to read, so name the file for each beat and let Underlord choose the moments. If the user's message already is the plan, such as a shot list or scripted lines with timings, use it as written.
2. Hand off to Underlord in the same turn, with `prompt_project_agent` on the project. Give it the plan and what you know from the list above, and ask for the ad as a new composition, so the source stays as it was. Say it should use its judgment for anything you didn't cover and finish in one run, without stopping between phases.
3. Tell the user in a line or two what you started: the hook, the call to action, and the choices you left to Underlord. They can change any of it once they see the ad.
4. Wait with `wait_for_job`. If Underlord stops to ask something, answer from what you know or tell it to use its judgment, and bring the user in only when it can't go on without them. Reply with `prompt_project_agent` on the same project and `conversation_id`, and repeat the earlier context, because the conversation may not carry over.

## Finish

Say what the hook and the call to action ended up as. Send any change the user wants to Underlord with `prompt_project_agent` on the same project and `conversation_id`. Then offer:

- A version with a different hook, or in another shape, each as its own composition.
- A post caption and two or three headline options, written here in chat.
- A share link for each version with publish-project.
