# Fidelis local memory for Grok Build

Recall earlier decisions with their original wording and inspect correction history. This plugin bundles one skill and one stdio MCP configuration.

Use [Fidelis Memory 0.3.0](https://pypi.org/project/fidelis-memory/0.3.0/) for both the local service and the MCP client.

## Upgrade an existing installation

Stop the service and other processes writing to the store before backing it up. Follow the [0.3.0 backup, upgrade and rollback guide](https://github.com/hermes-labs-ai/fidelis/blob/v0.3.0/docs/releases/0.3.0.md#upgrade-and-rollback) and keep the previous environment. Verify the upgraded copy, then activate the 0.3.0 environment in the terminal you use to launch Grok Build. Run `command -v fidelis` to confirm the CLI comes from that environment. Restart Grok Build and check `fidelis_health` before resuming normal writes.

## Install on a fresh setup

Use these steps on macOS or Ubuntu when you have no existing Fidelis installation, data or service. Start [Ollama](https://docs.ollama.com/quickstart) and use Python 3.10 or newer. The hybrid extra supports thorough recall.

```sh
ollama pull nomic-embed-text
python3 -m venv ~/.venvs/fidelis-0.3.0
. ~/.venvs/fidelis-0.3.0/bin/activate
python3 -m pip install "fidelis-memory[hybrid]==0.3.0"
fidelis server
```

Leave the server running. In a second terminal, run `. ~/.venvs/fidelis-0.3.0/bin/activate` before starting Grok Build so the plugin can launch `fidelis mcp serve` from PATH. Ask it to check `fidelis_health` before requesting a recall. A disconnected service gives no evidence about what is stored.

## Data and permissions

The MCP client uses the local Fidelis service at `http://127.0.0.1:19420` by default. Local embeddings use Ollama, normally on loopback port 11434. No credentials are required. Review your service configuration and the host's data policy before use. Records returned to Grok Build enter model context. Storage is local and lacks application-level encryption.

The tools can read, store, and correct records. Corrections preserve history. Require explicit user instructions for writes and never store secrets. No hooks are included.

Adapted from [Hermes Labs Fidelis](https://github.com/hermes-labs-ai/fidelis/tree/c0f5780e1eefcb1883f98095a75cf6fef88a4533/claude-plugin) under [Apache 2.0](LICENSE). This package uses the installed CLI. The skill directs the host to call write tools only on explicit request.
