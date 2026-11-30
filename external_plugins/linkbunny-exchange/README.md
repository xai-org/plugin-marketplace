# LinkBunny Exchange for Grok Build

Run contextual nofollow link exchanges for sites you control. The plugin adds the `linkbunny-exchange` Skill and LinkBunny's local MCP server, [`@linkbunny/mcp@0.1.11`](https://www.npmjs.com/package/@linkbunny/mcp/v/0.1.11) (MIT). Grok Build can check your LinkBunny account and sites, help you register a site and work through one link request at a time. You approve each account-changing call and publish placements through your own site workflow.

The first exchange is free for one site. Paid plans cover more. [Plans and limits](https://getlinkbunny.com/pricing)

## Sign in

You need Node.js 22 or newer with `npx` on Grok Build's PATH, and a LinkBunny account. In a terminal on the same machine, as the same user, run:

```sh
npx -y @linkbunny/mcp@0.1.11 login
```

The sign-in is stored in the macOS Keychain or Linux Secret Service. On Windows, or without a credential store, use `login --insecure-storage`, which keeps the keys unencrypted in a private file in your user config directory.

## Use it

Start with: "Use LinkBunny Exchange to call get_status once and pause." Keep the account-changing tools out of automatic approval; a check-in can reserve a link request.

## Network endpoints and credentials

- The MCP server runs locally through `npx` and sends HTTPS requests only to `https://api.getlinkbunny.com/v1`.
- Credentials: the LinkBunny sign-in saved by `login` (OS keychain), or an optional `LINKBUNNY_API_TOKEN` you supply privately. The plugin contains no credentials and reads no other files or environment variables.
- No hooks, daemon, polling, automatic retry or telemetry. The server never edits your website.

Tools: `get_status` and `get_backlinks` read your account. `create_profile`, `update_profile`, `check_in`, `report_assignment` and `reject_assignment` change it.

[Privacy policy](https://getlinkbunny.com/privacy) · [Terms](https://getlinkbunny.com/terms) · [Support](https://getlinkbunny.com/about)

Files here are MIT licensed, except the LinkBunny name.
