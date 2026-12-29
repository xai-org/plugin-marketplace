# Descript

Descript is a video and podcast editor you direct from Grok. Describe what you want to do. Turn a product demo into short social clips, clean up a podcast, or create a narrated walkthrough from a script. Transcribe recordings, remove filler words and retakes, improve audio, add captions, and translate videos. Publish the result or open the project in Descript to finish editing by hand.

Install the plugin in Grok Build and connect Descript. Sign in with your Descript account in the browser and choose a drive. No API key is required.

Try "Show me the name of the connected Descript drive." Then try "Make a captioned clip from this sample recording and give me the project link for review." Editing can change projects and consume plan credits. Check the result before publishing.

The plugin connects to https://api.descript.com/v2/mcp over Streamable HTTP. Descript handles sign-in at https://web.descript.com/authorize and token exchange at https://auth.descript.com. This package has no hooks or local executable.

[Setup and support](https://help.descript.com/developers/mcp/overview) · [Source](https://github.com/descriptinc/descript-mcp) · Apache-2.0 for the plugin configuration and skills.

## Skills

These [13 skills](https://github.com/descriptinc/descript-mcp/tree/9c67b57cf83b213a26de67138c45c1c1320401e7/skills) come from the Descript v1.2.0 plugin. Grok Build uses the SKILL.md files directly.

- [Turn an article into a video](skills/article-to-video/SKILL.md)
- [Edit many recordings the same way](skills/batch-edit-recordings/SKILL.md)
- [Create clips](skills/create-clips/SKILL.md)
- [Create a social ad](skills/create-social-ad/SKILL.md)
- [Edit podcast recording](skills/edit-podcast-recording/SKILL.md)
- [Edit talking-head video](skills/edit-talking-head-video/SKILL.md)
- [Transcribe a recording or export its transcript](skills/export-transcript/SKILL.md)
- [Find highlights](skills/find-highlights/SKILL.md)
- [Generate an animated story](skills/generate-an-animated-story/SKILL.md)
- [Get started with Descript](skills/getting-started/SKILL.md)
- [Publish a project](skills/publish-project/SKILL.md)
- [Turn a script into a video](skills/script-to-explainer-video/SKILL.md)
- [Translate and dub a video](skills/translate-subtitles-audio/SKILL.md)
