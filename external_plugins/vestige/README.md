# Vestige for Grok Build

Deterministic nervous system for AI coding agents written in Rust. Replaces probabilistic guesswork with hard sub-millisecond code rules, signed Strata causal logs, and offline Ed25519 in-toto DSSE Proof-Carrying PR attestations.

## What this plugin includes

- **MCP server:** `vestige-mcp-server@7.2.2` over local `stdio` exposing the 3-tool frontier: `recall`, `causal_walk`, and `remember`.
- **Skills:**
  - `vestige-guardrails` for hard pre-execution rules and signed receipt inspection.
  - `vestige-causal-debug` for root-cause tracing with `causal_walk` and Chesterton Fence checks before edits.
  - `vestige-proof-pr` for offline Ed25519 DSSE PR verification via `proof-carrying-pr-action@v1.0.1`.
- **Agents:**
  - `rust-auditor` for strict Rust 2024 code and security review.
  - `executioner` for single-line claim verification against durable Strata evidence.
  - `synthesis-composer` for compact evidence-to-decision guidance.

## Security and data handling

- **Local-first execution:** Runs entirely on the developer machine with zero cloud proxy and zero telemetry.
- **Network endpoints:** None called at runtime by the Vestige MCP server or local Strata ledger. The MCP launcher uses npm only to fetch the pinned `vestige-mcp-server@7.2.2` package.
- **Credentials required:** None. Zero API keys or external tokens are read or transmitted.
- **License:** AGPL-3.0-only with commercial licensing terms available in the upstream repository.

## Links

- Source repository: https://github.com/samvallad33/vestige
- GitHub Marketplace Action: https://github.com/marketplace/actions/vestige-proof-carrying-pr
- Official MCP Registry: `io.github.samvallad33/vestige`
- PyPI alternative install: `uvx vestige-mcp`
- Container image: `ghcr.io/samvallad33/vestige:7.2.2`
