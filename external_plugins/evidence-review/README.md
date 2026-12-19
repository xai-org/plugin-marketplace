# Hermes Labs Evidence Review for Grok Build

Connects Grok Build to the read-only Hermes Labs Evidence Review MCP at `https://hermes-labs.ai/api/mcp`. It offers tools for checking supplied evidence coverage and possible pass-rate bounds, checking brief readiness, viewing a synthetic reliability example, and finding a matching Diagnosis or Engineering scope.

## Install

Add the xAI plugin marketplace and install Evidence Review:

```bash
grok plugin marketplace add xai-org/plugin-marketplace
grok plugin install evidence-review
```

Review the trust prompt and the server URL before approving installation. This plugin uses one remote HTTPS MCP server; it adds no local commands, hooks, agents, skills, shell execution, or credentials.

The `assess_evidence_coverage` tool accepts integer counts: `expected_cases` is 1–100,000, and `observed_cases` and optional `observed_passes` are 0–100,000. For equally weighted pass/fail cases, set `observed_passes` only when known to see the lowest and highest possible pass rates across all planned cases. Omit it when unknown. The tool does not infer pass counts, verify evidence, or establish accuracy.

The tools otherwise accept only bounded counts, yes/no answers, and fixed categories. Send only coarse counts, flags, and categories. Keep prompts, transcripts, traces, logs, raw evidence, personal information, credentials, prices, and case descriptions out of MCP requests. The product's [data handling and service documentation](https://hermes-labs.ai/agentic/hermes-evidence-review/README.md) describes accepted inputs and links to the site privacy policy.
