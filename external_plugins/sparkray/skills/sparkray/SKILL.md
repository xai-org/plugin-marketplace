---
name: sparkray
description: Browse SparkRay image, video, audio, and LLM models, estimate exact USD quotes for free, and run spend-guarded media generation tasks through the SparkRay MCP server.
---

# SparkRay

Use the hosted SparkRay MCP server (`https://mcp.sparkray.ai/mcp`) to discover models, estimate exact USD costs before spending, run multimodal generation tasks, and manage saved assets.

## Spend-Safe Workflow

1. **Discover models (free):** Call `sparkray_models_list` and `sparkray_model_get` to inspect live model IDs, list prices, and input schemas. Never invent a model ID or input field.
2. **Quote before spending (free):** Call `sparkray_task_quote` (or `sparkray_quotes_compare` across 2–8 models) for the exact `model` and `input`. Stop if no positive decimal USD amount is returned.
3. **Require explicit approval:** Present `amountUsd` (and `worstCaseUsd` when higher) to the user and obtain explicit confirmation before calling `sparkray_task_create`, `sparkray_task_retry`, or `sparkray_prompt_enhance`.
4. **Create with idempotency:** Pass `maxCostUsd` when the client cannot display a confirmation prompt, and reuse the same `idempotencyKey` if a create call times out so tasks are never billed twice.
5. **Poll and deliver:** Poll with `sparkray_task_wait` or `sparkray_task_get` until a terminal state (`succeeded`, `failed`, `expired`, `canceled`). Treat `reviewPending: true` as in progress and keep polling. Generate fresh short-lived download links with `sparkray_download_url_create` instead of storing signed URLs.

## Hosted Endpoint Notes

- For remote media inputs on the hosted server, pass public HTTPS URLs, import them with `sparkray_file_import`, or reuse saved `sparkray://a/<id>` asset URIs.
- Never log, echo, or commit API keys or signed download URLs.
- Documentation: <https://sparkray.ai/docs/mcp>
