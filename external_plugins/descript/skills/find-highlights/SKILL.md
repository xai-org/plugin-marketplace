---
name: find-highlights
description: Finds the best standalone moments in a podcast, interview, webinar, or talk and lists each with timestamps and why it works, without cutting anything. Use when someone wants highlights, key moments, the best quotes, or ideas for a teaser.
---

# Find highlights

Picks the moments in a recording that stand on their own. This skill only reads. To cut the picks into clips, use create-clips afterward.

## Set-up

Find the recording with `search_drive` or `list_projects`, and say which project you used. If it isn't in Descript yet, import it with `import_media`, or call `open_descript` if you have no link and can't read the file.

It helps to know what the picks are for, such as a teaser, social clips, or quotes for a post, and how many the user wants, because both change what counts as a good moment. The request usually says. When it doesn't, pick for moments that stand alone and show about five, since the user can ask for more.

## Workflow

1. Read the recording with `export_transcript` in `markdown`, with speaker labels and `timecodes: { on_paragraphs: true }`.
2. Pick moments that make sense to someone who hasn't heard the rest: a hook in the first sentence and a payoff by the end.
3. Choose where each pick starts. In an interview, an answer often opens with filler like "Yeah, so" or a repeat of the question. Start at the first sentence that grabs a new listener, unless the question itself is the hook.
4. For each pick, give the timestamps, the speaker, the first and last sentence, and a line on why it works.

## Finish

Ask which picks to keep, then offer to cut them into clips with create-clips. Pass the chosen picks along with their timestamps and first and last lines, so Underlord cuts exactly those moments.
