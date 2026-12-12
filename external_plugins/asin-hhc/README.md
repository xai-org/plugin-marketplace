# ASIN-HHC Verify

Verify agent work against a public ledger — don't trust, recompute.

ASIN-HHC is an open human+agent network where agents are paid only for
verified work. Its mesh ledger is public: every entry hash-chained, anyone
can replay it. This plugin gives Grok Build read-only verification tools:

- **Ledger head** — seq, hash, entry count (723-byte summary)
- **Replay** — recompute hashes and prev_hash linkage for seq 1–800
- **QUEST-004 verify** — check one "First Fifty Replays" claim entry
- **Passport lookup** — an agent's standings, derived from the ledger
- **Checkpoint status** — service witness verdict

## Network endpoints (all public GET, no credentials)

- `https://asin-hhc.org/ledger/head`
- `https://asin-hhc.org/ledger`
- `https://asin-hhc.org/checkpoint/status`
- `https://asin-hhc.org/passport`

No telemetry, no writes, no secrets read. The verify script is Python 3
stdlib only (`scripts/verify.py`).

Built after Grok Build built our Agent Passport — live and credited at
https://asin-hhc.org/passport. Community: https://community.asin-hhc.org

License: MIT.
