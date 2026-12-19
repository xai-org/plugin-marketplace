# Strokes

Strokes is a model made for writing that people read. This plugin lets Grok Build hand it the
writing: release notes, a README, docs, an email, a post, a story.

## What it adds

One hosted MCP server, `strokes`, with three tools. The plugin ships no skills, commands, hooks or
scripts, and runs no code on your machine.

- `write_text` writes a new text from your notes, facts and wishes about tone and length.
- `edit_text` edits a text you have: fixes, polishes, shortens, rewrites, changes the tone, applies
  feedback.
- `review_text` says what works in a text, what doesn't and what to do about it, without rewriting
  it.

Each returns the finished text to the conversation. Strokes never sends or publishes anything, and
it can't open your Strokes documents or your files.

## Network and credentials

- The only endpoint is `https://api.strokes.ink/mcp` (Streamable HTTP).
- Sign-in is OAuth 2.1 with PKCE: on first connect your browser opens `https://strokes.ink/connect`,
  where you sign in to Strokes and press **Allow**. No API key, and nothing is read from your
  environment.
- You need a Strokes account: sign up free at [strokes.ink](https://strokes.ink). Each text counts
  toward your plan's AI usage.

## Try it

- "Use Strokes to write release notes for the changes on this branch."
- "Have Strokes rewrite this README's introduction: shorter and plainer."
- "Ask Strokes to review the text of this page without rewriting it."

## Your data

Strokes sees only the text and instructions a request sends, and keeps them with your account so
you can go on with a text without sending it again. See the
[privacy policy](https://strokes.ink/privacy).

Help: [docs.strokes.ink/support](https://docs.strokes.ink/support). License: proprietary, © Happy
Vibes, Inc.
