# Zoo for Grok Build

Create and edit parametric CAD models in Zoo's KCL language. Preview a part,
measure its geometry, look up KCL functions, or start from a public Zoo
Aquarium design.

## Connect

1. Sign in to [Zoo Developer Settings](https://zoo.dev/account/developer)
   and create a dedicated API token for an account with the access you need.
2. Set `ZOO_API_TOKEN` in the environment that launches Grok Build. Use a
   secret manager or enter the token at a hidden prompt. Keep it out of
   source files, chat, and shell history.
3. Enable **zoo** in Grok Build's `/plugins` menu. Open `/mcps` and
   check the **zoo** connection. Restart Grok Build if you changed the
   environment after launching it.

## Try it

- “Use Zoo to create a solid 20 mm cube. Show an isometric view, give me
  the editable KCL, and measure its volume in mm³.” Expect **8,000 mm³**.
- “Change the edge length to 25 mm and show how the volume changed.”
  Expect **15,625 mm³** for the new cube.
- “Find Spur Gear in Zoo Aquarium. Show one parameter from its main.kcl
  and explain what it controls.”

## Data and permissions

Grok Build expands `${ZOO_API_TOKEN}` in the Authorization header and
connects to `https://api.zoo.dev/mcp` over HTTPS. This is the plugin's
only configured endpoint. Zoo processes the KCL, CAD data, project details,
queries, and job inputs included in tool calls. Local paths are inaccessible
to the hosted server.

The connector uses your Zoo account's permissions. It can read private
projects and organization datasets, create projects, write or delete project
files, and submit or cancel hosted jobs. Review tool requests before allowing
changes. You can revoke the token in Zoo Developer Settings. The plugin
includes no hooks, install scripts, or local server.

[Zoo MCP documentation](https://zoo.dev/docs/developer-tools/mcp) ·
[Server source](https://github.com/KittyCAD/mcp) ·
[Privacy](https://zoo.dev/privacy-policy) · [Support](https://zoo.dev/contact)

## License

The plugin configuration, skill, and documentation are [MIT licensed](LICENSE).
Zoo retains its rights to the Zoo name and logo. The license does not cover
the hosted service or the logo in `assets/`.
