# SparkRay Plugin

Official [SparkRay](https://sparkray.ai) remote MCP plugin for browsing 195+ multimodal AI models (image, video, audio, and text), estimating exact USD costs for free, and running spend-guarded generation tasks.

## Network & Authentication

- **Remote MCP endpoint:** `https://mcp.sparkray.ai/mcp` (Streamable HTTP)
- **Authentication:** OAuth 2.1 auto-discovery via `https://mcp.sparkray.ai/.well-known/oauth-protected-resource` (with per-session daily spend caps on `https://sparkray.ai/oauth/consent`) or a direct `Authorization: Bearer sk-sr-...` API key from `https://sparkray.ai/console/keys`.
- **Billing:** Direct USD pay-as-you-go metering. Catalog reads and exact USD quotes are free; paid task creation and prompt enhancement fail closed without a usable quote and explicit user confirmation.

## Source & Documentation

- Documentation: <https://sparkray.ai/docs/mcp>
- MCP Server Repository: <https://github.com/sparkray-ai/sparkray-mcp>
- Agent Skill Repository: <https://github.com/sparkray-ai/sparkray-skill>
- Support: `support@sparkray.ai`

## License

MIT — see [LICENSE](LICENSE).
