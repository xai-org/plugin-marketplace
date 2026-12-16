---
name: kaiqr
description: >-
  Work with KaiQR dynamic QR codes through the KaiQR MCP server: create QR codes
  (website, Wi-Fi, vCard, WhatsApp, email, SMS), change where an already printed
  code points, rename, pause and resume codes, and read scan statistics by day,
  country and device. Use whenever "KaiQR", "kaiqr", a kaiqr.com or r.kaiqr.com
  link, or the user's KaiQR codes, scans or account come up.
---

# KaiQR

KaiQR makes dynamic QR codes. Each code points to a short link
(`https://r.kaiqr.com/<code>`) that redirects to a destination the owner can
change at any time, so a code on a menu, flyer, package or sign never needs
reprinting. The `kaiqr` MCP server bundled with this plugin acts on the signed-in
owner's KaiQR workspace.

## Tools

| Tool | Kind | Use it to |
|---|---|---|
| `get_account` | read | See the workspace name, plan, renewal or trial date, QR count and limits |
| `list_qr_codes` | read | List codes with destination, status, short link and total scans; filter by name or active/paused |
| `get_qr_code` | read | Get one code's details, scans and PNG/SVG image links |
| `get_scan_stats` | read | Scans for one code or the whole workspace: totals, per day, top countries, devices (up to 365 days) |
| `create_qr_code` | write | Create a code; returns the image plus PNG/SVG links and the short link |
| `update_qr_destination` | write | Change where an existing (possibly printed) code points |
| `rename_qr_code` | write | Rename a code |
| `pause_qr_code` / `resume_qr_code` | write | Stop a code from redirecting, or turn it back on |

There is no delete tool. Codes are deleted only on kaiqr.com.

## How to use them well

- Call `list_qr_codes` before acting on a code the user names, and use the exact
  `code` it returns. Never guess a code.
- To change a destination, use `update_qr_destination` on the existing code. Do not
  create a new code: the printed one would stop being the one that changes.
- Before pausing a code, say what will happen: anyone scanning it sees a paused
  page until it is resumed.
- Show the QR image (or its PNG link) and the short link after creating a code.
  Suggest the SVG link for print.
- Destinations must be public `https://` links (or `mailto:`, `tel:`, `sms:`).
  Unsafe or private links are refused; pass the error message to the user.
- Writes need an active KaiQR Premium plan or trial. If a tool returns
  `plan_required`, tell the user plainly and give the billing link it returns.
- Scan statistics are aggregated counts; they never identify the people who scanned.

## Plan and limits

KaiQR Premium costs $4.99/month; new subscribers get a 1-day free trial (card
required, cancel anytime). Tool calls are limited to 60 per minute per account.
Docs: https://kaiqr.com/developers#account-mcp
