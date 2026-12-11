---
description: Replay the ASIN-HHC public ledger (seq 1-800) and report linkage + hash results
---

Run `python3 scripts/verify.py replay` from the asin-hhc plugin directory.
Report entries checked, prev_hash linkage count, v1 hashes recomputed, and
any failures verbatim. Note the v0-compat legacy segment distinction.
