---
name: vestige-causal-debug
description: Trace failures backward to exact commits with causal_walk and inspect Chesterton Fence guards before modifying code.
---

# Vestige Causal Debugging

Start every debugging loop from recorded causal history inside Strata instead of blind guessing or speculative edits.

## Workflow

1. Stop making blind edits after a test failure, build break, or runtime error.
2. Call `causal_walk` with `start_points` or `from_handle` pointed at the failing test, stack frame, or memory handle, or call `recall` by exact handle.
3. When a suspect commit appears, invoke `causal_walk` with `action="prove"` for deterministic bisect verification before patching.
4. Before editing guarded code, inspect its rationale with `causal_walk` using `action="fence"`.
5. Record the verified fix with `remember` anchored to exact `files`, `repo_path`, and `decision_why`. Pass `supersedes` or `closes` to retire outdated beliefs.
