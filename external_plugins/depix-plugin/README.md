# DEPIX plugin

DEPIX turns a written design brief into design assets: concept sketches, production renders,
alternative directions, colour and trim studies, films and 3D models for vehicles, yachts,
architecture, interiors, fashion and products. This plugin connects Grok Build to the hosted DEPIX
server; it ships no code, hooks or skills, only the MCP server entry in `.mcp.json`.

## Setup

1. Enable the plugin.
2. On first use, Grok Build opens the DEPIX sign-in page (OAuth 2.1 with PKCE and dynamic client
   registration). Sign in with your DEPIX key. Keys are issued by DEPIX: email support@depix.ai.

## Network endpoints and credentials

- Network endpoint: `https://depix-public-mcp-64662912017.us-east1.run.app/mcp` (streamable HTTP),
  operated by Depix Technologies, Inc. It receives only the brief, settings and images a request sends.
- Credentials: an OAuth access token issued by DEPIX after you sign in. The plugin reads no local
  files, environment variables or secrets.

## Links

- Documentation: https://depix-public-mcp-64662912017.us-east1.run.app/docs
- Privacy policy: https://depix-public-mcp-64662912017.us-east1.run.app/privacy
- Terms of service: https://depix-public-mcp-64662912017.us-east1.run.app/terms
- Public listing repository: https://github.com/depixai/depix-plugin
- Official MCP Registry: `ai.depix/plugin`
- Support: support@depix.ai

## License

The files in this directory are released under the MIT License (see `LICENSE`). Use of the DEPIX
service is governed by its terms of service.
