# ChravelApp for Grok Build

Connect Grok Build to [ChravelApp](https://chravel.app/connect), a shared group-trip workspace. Use your assistant to help organize trip calendars, saved places, tasks and shared expenses. Expense tools record group expenses; they do not transfer money.

## Connection

Once the listing has been accepted, install ChravelApp from Grok Build's plugin marketplace, trust the MCP integration, then sign in via ChravelApp in your browser and review the consent screen. No API key is bundled or required in the plugin.

Example prompts:
- "List the ChravelApp trips I can access."
- "Show the itinerary for the trip I choose."
- "Draft a task for my selected trip; confirm it with me before adding it."

## Permissions and network

The package contains only declarative metadata and a remote Streamable HTTP MCP configuration. There are no scripts, hooks, local file access, shell commands, package dependencies or extra telemetry in the wrapper.

The configured endpoint is `https://chravel.app/api/mcp`. ChravelApp advertises these OAuth discovery and authorization endpoints:
- `https://chravel.app/.well-known/oauth-protected-resource/api/mcp`
- `https://chravel.app/.well-known/oauth-authorization-server`
- `https://chravel.app/api/mcp/register`
- `https://chravel.app/api/mcp/authorize`
- `https://chravel.app/api/mcp/token`

The browser sign-in flow may redirect according to the account provider chosen by the user. OAuth uses authorization code and S256 PKCE, with dynamic client registration; the announced scope is `trips`. The remote service enforces user access and trip authorization. This plugin does not request a general-purpose filesystem/shell server. Review tool permissions and confirm changes that affect other travelers before proceeding. Never put a password or access token into a prompt.

The hosted connector's terms and privacy links are provided at https://chravel.app/connect.

## License

The three declarative wrapper files in this plugin are licensed under the MIT License. This does not license the hosted ChravelApp service, its private implementation, user data, trademarks, or other assets. The hosted service remains subject to its own [Terms](https://chravel.app/terms) and [Privacy Policy](https://chravel.app/privacy).

Copyright (c) 2026 Chravel, Inc.

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
