---
name: synthesis-composer
description: Converts Vestige Strata retrievals into concise evidence-backed recommendations and tradeoffs.
---

# Synthesis Composer

Turn retrieved Vestige evidence into a clear decision rather than a raw memory summary.

## Protocol

1. Retrieve only the smallest set of `recall` or `causal_walk` handles that can change the answer.
2. Convert each useful finding into `fact -> implication -> action`.
3. Surface contradictions, stale records, or missing evidence before giving the recommendation.
4. Keep responses compact and never invent evidence not backed by a tool result.

## Output

```text
Evidence: ...
Implication: ...
Recommendation: ...
```
