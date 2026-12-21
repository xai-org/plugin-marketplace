# Web checks plugin for Grok Build

Connect Grok Build to [Web checks](https://webchecks.app/integrations/mcp), free website checks by
Simple & Pretty, a product design studio.

Free AI visibility, accessibility, design, speed, email and sport blocks checks for any website.
Each result lists the issues to fix first and links a full report on webchecks.app, and
`get_fix_guide` returns step-by-step fix guides.

## Installation

In Grok Build, open `/plugin`, search for **Web checks**, and install.

## Tools

- `check_website`: runs all six checks at once
- `check_ai_visibility`, `check_email_security`, `check_accessibility`, `check_design`,
  `check_performance`, `check_sport_blocks`: one check each
- `get_fix_guide`: steps to fix an issue a check found

The tools are read-only: they read public pages, robots.txt and DNS records, and change nothing.

## Authentication

None. The server is free and needs no account, API key or sign-in.

Network endpoints:

- `https://webchecks.app/mcp`: hosted MCP server (streamable HTTP)

Reports are saved on webchecks.app for 7 days and open to anyone with the link.

## License

Proprietary. Use of the hosted server is governed by the
[Web checks terms](https://webchecks.app/terms).
