# Evidence Review for Claude Code

Connects Claude Code to the read-only Hermes Labs Evidence Review MCP at `https://hermes-labs.ai/api/mcp`. The server offers four tools: assess evidence coverage, inspect an AI reliability example, check brief readiness, and find a matching Diagnosis or Engineering scope.

## Install

Install the plugin from the Hermes Labs catalog:

```bash
claude plugin marketplace add hermes-labs-ai/plugins
claude plugin install evidence-review@hermes-labs
```

The tools accept only bounded counts, yes/no answers and fixed categories. Send only coarse counts, flags and categories; keep prompts, transcripts, traces, logs, raw evidence, personal information, credentials, prices and case descriptions out of MCP requests.

[Data handling and service documentation](https://hermes-labs.ai/agentic/hermes-evidence-review/README.md) describes accepted inputs and links to the applicable site privacy policy.
