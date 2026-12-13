# Fidelis local memory for Grok Build

Recall earlier decisions with their original wording and inspect correction history. This preview bundles one skill and one stdio MCP configuration.

## Before use

Install [fidelis-memory 0.3.0rc1](https://pypi.org/project/fidelis-memory/0.3.0rc1/) separately. Put its trusted `fidelis` executable on the path Grok Build uses. Follow the [upstream instructions](https://github.com/hermes-labs-ai/fidelis/tree/dd50ccfdcc1da1c7d41592255228aa4c06b1bc6d/claude-plugin) for the local server and Ollama. The plugin launches `fidelis mcp serve` over stdio. Ask Grok Build to check `fidelis_health` before requesting a recall. A disconnected service gives no evidence about what is stored.

## Data and permissions

The MCP client uses the local Fidelis service at `http://127.0.0.1:19420` by default. Local embeddings use Ollama, normally on loopback port 11434. No credentials are required. Review your service configuration and the host's data policy before use. Records returned to Grok Build enter model context. Storage is local and lacks application-level encryption.

The tools can read, store, and correct records. Corrections preserve history. Require explicit user instructions for writes and never store secrets. No hooks are included.

Adapted from [Hermes Labs Fidelis](https://github.com/hermes-labs-ai/fidelis/tree/dd50ccfdcc1da1c7d41592255228aa4c06b1bc6d/claude-plugin) under [Apache 2.0](LICENSE). This package uses the installed CLI instead of a package downloader and requires explicit write requests.
