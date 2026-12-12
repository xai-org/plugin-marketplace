# Pretty QR for Grok Build

Create branded QR codes with the hosted [Pretty QR](https://pretty-qr.com) MCP server.

## Installation

Once accepted into the xAI marketplace, open `/plugin` in Grok Build, search
for **Pretty QR**, and install.

Try: "Use Pretty QR to make an SVG QR code for https://example.com in #155dfc
with rounded modules and a 'Scan me' frame, and save it to `public/qr.svg`."

## Components and permissions

This plugin contains one HTTP MCP connection and one workflow skill. It has no
scripts, lifecycle hooks, local executables, or dependency installation.

Tools exposed by the server:

| Tool | What it does |
| --- | --- |
| `list_templates` | Lists the design templates with preview images |
| `create_qr_code` | Returns a 2048 px PNG or an SVG QR code |
| `open_in_editor` | Saves the design to the connected Pretty QR account and returns an editor link |
| `create_file_upload` | Starts hosting a photo, video, audio file or PDF for a file QR code |

## Network and authentication

- `https://pretty-qr.com/api/mcp`: hosted MCP tools over HTTP.
- Upload URLs returned by `create_file_upload`: used only for files the user
  asks to host.

Tool calls need a Pretty QR account. The host handles sign-in through the OAuth
flow advertised by `pretty-qr.com`. No API key or credentials are bundled in
this plugin, and it does not read local secrets or environment variables.

## Ownership and license

Maintained by Pretty QR (https://pretty-qr.com). Plugin files are MIT licensed.
