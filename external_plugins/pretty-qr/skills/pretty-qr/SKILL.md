---
name: pretty-qr
description: Create branded QR codes (PNG or SVG) through the Pretty QR MCP connector when the user asks to use Pretty QR.
---

# Pretty QR

Use the hosted Pretty QR tools to make QR codes that match a brand.

## Make a QR code

1. If the user wants a starting style, call `list_templates` and pick a template id.
2. Call `create_qr_code` with `content` (the URL or text), an optional
   `template`, and optional `design` overrides: `foregroundStyle.colors`
   (one color, or 2-5 for a gradient), `backgroundColor`, `moduleShape`,
   `eyeShape`, `shape`, `frame` and `logo`.
3. Use `format: "svg"` for web and code projects, and `png` (2048 px) for print
   or images. Save the file where the user asks.

Keep enough contrast between the code and the background so phones can scan it.
A logo larger than about 0.3 of the code can make it hard to scan.

## Edit in the browser

Call `open_in_editor` with the same arguments to save the design to the user's
Pretty QR account and give them a link to finish it in the editor.

## QR code for a file

Call `create_file_upload` with the file name, upload the file with the returned
command, then call `create_qr_code` with `content` set to the returned `file_url`.
Ask before uploading any local file.
