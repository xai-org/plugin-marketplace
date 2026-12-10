# Swif.ai UEM

Your Swif devices and people

## About

Swif.ai is a UEM software platform that connects Grok to your unique Swif.ai device management tenant. This plugin can be used to control your Macs, Windows, Linux, iOS and Android devices with Chromebooks and GoogleBooks coming soon.

You can ask about your organization's devices, employees, teams, and the applications and browser extensions installed across your fleet. Find devices by team, owner or status. See who is in a team. Look up one person's profile and the devices they own. Check which apps or extensions a device runs, read a device's custom extension attributes, or find every device with a given application. See what Swif's supply-chain scanner found on a team's devices: leaked credentials, always masked so no part of a secret is shown, known-malicious packages, and vulnerable packages with their severity, and check whether a CVE or package is present and on which devices. Get a team's Swif agent installer download links for Mac, Windows, Linux and iOS. Add an employee, move one to another team, update an employee's name, email, job title, department, manager or onboarding status, mark an employee as offboarding, delete an employee, or set or remove a device's custom extension attributes, when you ask and after confirming the details with you. Every delete of an employee asks for your approval and cannot be undone.

Swif cannot lock or wipe devices or change their settings, and cannot deactivate employees from this tool for your organizations safety. Offboarding here only marks the employee's status; app access, devices and Swif's offboarding plan stay in the Swif admin dashboard. You can connect with your Swif API key, and only your organization's data is visible.

This is designed for IT and security teams that manage their devices with Swif. This requires a Swif.ai UEM account and an API key from the Swif admin console.

| | |
|---|---|
| Developer | Swifteam Inc |
| Package name | swif |
| Category | Productivity |
| Capabilities | List teams, devices and employees, Filter devices and employees by team, See one employee's profile and devices, See the apps and browser extensions on a device, See a device's custom extension attributes, See which devices are compliant, and why not, Find every device with a given app, See supply-chain scan findings: masked credentials, malicious and vulnerable packages, Check which devices a CVE or package affects, Get a team's agent installer download links, Add an employee, Move an employee to another team, Update an employee's details, Mark an employee as offboarding, Delete an employee, with your approval, Set or remove a device's custom extension attributes |
| Website | https://swif.ai |
| Support | https://swif.ai/support |
| Privacy policy | https://swif.ai/privacy-policy |
| Terms of service | https://swif.ai/terms |

## Installation

In Grok Build, open `/marketplace`, find **swif**, and press `i`. Or from the terminal:

```sh
grok plugin install swif --trust
```

On first use, open `/mcps`, select **swif** and press `i`. Grok opens the Swif connect
page in your browser. Enter a Swif API key from the Swif admin console there, once.
Never paste the key into chat.

You need a Swif.ai account and an API key from the Swif admin console. US and EU
organizations both connect through the same server.

## What you get

- **MCP server** `swif` at `https://mcp.swifteam.com/mcp` (Streamable HTTP, OAuth 2.1).
- **Skill** `swif`: how to use the Swif tools well. Resolve teams by id before
  filtering, use Swif's own compliance verdict, report incomplete pages and scans, and
  confirm before any write.

### Tools

| Tool | What it does | Writes |
|---|---|---|
| `list_teams` | The organization's teams and their ids | no |
| `get_team_installers` | One team's Swif agent installers and download links, one per platform | no |
| `list_devices` | Devices with owner, OS, encryption, last check-in, team, and Swif's compliance verdict with reasons. Can filter by team | no |
| `list_employees` | Employees, filterable by team | no |
| `get_employee` | One employee's profile and the active devices they own | no |
| `list_device_applications` | The apps installed on one device | no |
| `list_device_extensions` | The browser extensions on one device | no |
| `get_device_extension_attributes` | One device's extension attributes: admin-defined custom fields such as an asset tag | no |
| `find_devices_with_application` | Every device that has a given app | no |
| `list_supply_chain_devices` | One team's devices with a supply-chain scan report and their counts of leaked credentials, malicious and vulnerable packages | no |
| `get_supply_chain_device_report` | One device's scan findings. Credentials are always masked as `****` with a fingerprint | no |
| `list_supply_chain_vulnerabilities` | One team's active vulnerabilities, with severity and devices affected | no |
| `list_malicious_packages` | One team's active malicious packages | no |
| `get_supply_chain_summary` | One team's supply-chain totals | no |
| `get_supply_chain_vulnerability` | Finds a CVE, advisory id or package, matching aliases, and lists the affected devices | no |
| `create_employee` | Adds an employee: name, one email, and optional position, department and team | yes |
| `update_employee_team` | Moves an employee to another team. Changes nothing else | yes |
| `update_employee` | Changes an employee's name, email, job title, department, manager, or status between active and onboarding | yes |
| `offboard_employee` | Marks an active or onboarding employee as offboarding. Changes only their status | yes |
| `delete_employee` | Deletes an employee. Cannot be undone; needs your approval every time, and Swif refuses while they own an active device | yes |
| `set_device_extension_attributes` | Sets values of one device's extension attributes: admin-defined custom fields such as an asset tag. Only keys the device already has | yes |
| `delete_device_extension_attributes` | Removes values from one device's extension attributes; a key with a default shows it again | yes |

Every tool carries MCP annotations (`readOnlyHint`, `destructiveHint`,
`idempotentHint`), so Grok can tell a lookup from a change before calling it.

## Example prompts

- "Which devices are in the QA team?"
- "How many devices in the QA team are compliant, and why are the others not?"
- "Which devices have Zoom installed?"
- "Give me the Mac installer for the QA team."
- "Give me an overview of our supply-chain scan results."
- "Are any of our devices affected by CVE-2020-7471?"
- "What browser extensions are on Jane Doe's laptop?"
- "What devices does Jane Doe have?"
- "Add Jane Doe, jane@example.com, to the QA team."
- "Change Jane Doe's job title to Senior Engineer."
- "Jane Doe is leaving. Offboard her in Swif."
- "Set the asset tag on Jane Doe's laptop to LAPTOP-0042."

## Authentication and network

The plugin connects only to `https://mcp.swifteam.com`. Authentication is OAuth 2.1
authorization code with PKCE and dynamic client registration; Grok handles the flow and
receives the callback on `http://127.0.0.1:<port>/callback` on your own computer.

Network endpoints:

- `https://mcp.swifteam.com/mcp`: hosted MCP (Streamable HTTP)
- `https://mcp.swifteam.com/api/auth/oauth2/authorize`, `/token`, `/register`,
  `/revoke`, and `/api/auth/jwks`: OAuth 2.1 and dynamic client registration
- `https://mcp.swifteam.com/.well-known/oauth-protected-resource/mcp` and
  `/.well-known/oauth-authorization-server`: discovery metadata
- `https://mcp.swifteam.com/connect`: the page where you enter your Swif API key during
  sign-in

Credentials: a Swif API key. You enter it once on the Swif connect page in your browser.
Swif stores it encrypted on its servers, tied to that connection, and uses it to call
the Swif API for your organization. Grok receives only an OAuth token for the Swif MCP
server, never the API key. Grok stores that token locally in
`~/.grok/mcp_credentials.json`, as it does for every OAuth MCP server.

The plugin ships no code, hooks, commands or agents, and requests no filesystem or shell
access.

To stop using the plugin, uninstall it with `grok plugin uninstall swif`. To cut off
access entirely, revoke the API key in the Swif admin console; the connection stops
working on its next call.

## License

MIT for the files in this plugin. Use of the hosted Swif MCP server and the Swif
service is governed by the [Swif terms](https://swif.ai/terms) and
[privacy policy](https://swif.ai/privacy-policy).
