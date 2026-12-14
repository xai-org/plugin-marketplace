# Fidelis local memory for Grok Build

Recall earlier decisions with their original wording and inspect correction history. This preview bundles one skill and one stdio MCP configuration.

## Before use

Use [Fidelis Memory 0.3.0rc2](https://pypi.org/project/fidelis-memory/0.3.0rc2/) for both the local service and the MCP client. For an existing store, follow the [backup and upgrade instructions](https://github.com/hermes-labs-ai/fidelis/blob/a812b44d0f71776117e492e6c1770121dd5e340f/docs/releases/0.3.0rc2.md) first.

For a fresh installation on macOS or Ubuntu, start [Ollama](https://docs.ollama.com/quickstart) and run these commands with Python 3.10 or newer. The hybrid extra supports thorough recall.

```sh
ollama pull nomic-embed-text
python3 -m venv ~/.venvs/fidelis-rc2
. ~/.venvs/fidelis-rc2/bin/activate
python3 -m pip install "fidelis-memory[hybrid]==0.3.0rc2"
fidelis server
```

Leave the server running. In a second terminal, run `. ~/.venvs/fidelis-rc2/bin/activate` before starting Grok Build so the plugin can launch `fidelis mcp serve` from PATH. Restart Grok Build after upgrading. Ask it to check `fidelis_health` before requesting a recall. A disconnected service gives no evidence about what is stored.

## Data and permissions

The MCP client uses the local Fidelis service at `http://127.0.0.1:19420` by default. Local embeddings use Ollama, normally on loopback port 11434. No credentials are required. Review your service configuration and the host's data policy before use. Records returned to Grok Build enter model context. Storage is local and lacks application-level encryption.

The tools can read, store, and correct records. Corrections preserve history. Require explicit user instructions for writes and never store secrets. No hooks are included.

Adapted from [Hermes Labs Fidelis](https://github.com/hermes-labs-ai/fidelis/tree/a812b44d0f71776117e492e6c1770121dd5e340f/claude-plugin) under [Apache 2.0](LICENSE). This package uses the installed CLI instead of a package downloader and requires explicit write requests.
