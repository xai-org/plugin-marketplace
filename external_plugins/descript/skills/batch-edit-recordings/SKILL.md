---
name: batch-edit-recordings
description: Runs one edit across many recordings, like cleaning up every episode in a folder or making vertical versions of a series. Tests it on the first recording, then runs the rest and reports links. Use when someone has a folder, series, or backlog to process the same way.
---

# Edit many recordings the same way

Runs one edit across many projects. Underlord works inside one project at a time, so the planning, the fan-out, and the report happen here.

## Set-up

- Which recordings. This is the one thing to ask about, when the request leaves it unclear. List projects with `list_projects` (`folder_path` for a folder) or `search_drive`. Recordings that aren't in Descript yet each go into their own project with `import_media` and a `project_name`.
- The edit, written once as a prompt Underlord can follow on every recording. If it matches another skill here (create-clips, edit-podcast-recording, edit-talking-head-video), use that skill's hand-off wording and pass what it lists as worth understanding. If none matches, describe the changes in plain words from what the user asked, such as "remove the filler words and add captions." Either way, add that Underlord should use its judgment for the rest and finish in one run.

Ask for each edit as a new composition, so every original stays as it was. Choices the user left open, such as how the captions look, are Underlord's to make on the first recording. Ask it to describe what it chose, and add that description to the prompt, because the rest of the batch should match.

Tell the user in a few lines which recordings you found, the edit you'll apply, and that each recording is its own job. Start the first one in the same message.

## Workflow

1. Run the first recording. Send the prompt with `prompt_project_agent`, wait with `wait_for_job`, and share the link. Then pause for the user to look. This is the one checkpoint in the skill, and it's here because a mistake in the prompt would repeat across every recording. If the user already said to run them all, skip the pause and go on.
2. Run the rest. Start one job per project, a few at a time. Keep to one job per project, because two jobs in the same project can undo each other.
3. Track project, `job_id`, and state. Call `wait_for_job` on each until it stops, and report progress as jobs finish.
4. If Underlord asks a question in one job, answer from the prompt when it covers it, or tell it to use its judgment. Ask the user only when it can't go on without them, and use that answer for every project.
5. If a job fails, list it as failed with the reason and carry on with the others.

## Finish

Give a table: project, what changed, link, and any that failed. Then offer to publish them with publish-project or to export each transcript.
