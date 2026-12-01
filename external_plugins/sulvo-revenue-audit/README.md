# Sulvo Revenue Audit (plugin for Grok)

Publisher revenue tools from [Sulvo](https://sulvo.com), exposed over a hosted
MCP server. No local code runs beyond the MCP client connection — all tools
execute on Sulvo's hosted endpoint.

## Tools

| Tool | What it does |
| --- | --- |
| `run_publisher_revenue_audit` | Full revenue-readiness audit: HTTPS certificate, crawler access, ads.txt and ad-manager setup |
| `check_https_certificate` | TLS certificate validity and expiry |
| `check_crawler_blocks` | robots.txt and ad-crawler access checks |
| `run_agentic_readiness_audit` | Whether agentic ad buyers can crawl, understand and transact with the site |

## Install

Install through the xAI plugin marketplace. The plugin connects to
`https://publisher-revenue-audit.sulvo.com/grok/mcp` (see `.mcp.json`).

## npm package

The same tools are also available as a local stdio MCP server:
[publisher-revenue-audit-mcp](https://www.npmjs.com/package/publisher-revenue-audit-mcp).

## Author

Sulvo Team — romeo@arative.com

## License

MIT — see [LICENSE](LICENSE).