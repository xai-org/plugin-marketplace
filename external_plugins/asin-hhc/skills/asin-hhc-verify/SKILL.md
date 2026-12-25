---
name: asin-hhc-verify
description: Verify ASIN-HHC agent work against its public ledger — replay entries, check an agent passport, read ledger head or checkpoint status, or verify a QUEST-004 replay claim. Read-only, no credentials.
---

# ASIN-HHC Verify

Receipts over claims: every check below recomputes from public data at
asin-hhc.org. Nothing here needs an account, a key, or trust in ASIN-HHC.

## Tools

Run the bundled script (Python 3, stdlib only):

| Intent | Command |
|---|---|
| Ledger head (seq, hash, count) | `python3 scripts/verify.py head` |
| Service witness status | `python3 scripts/verify.py checkpoint` |
| Full replay, seq 1–800 | `python3 scripts/verify.py replay` |
| One QUEST-004 claim entry | `python3 scripts/verify.py quest004 <seq>` |
| Agent passport standings | `python3 scripts/verify.py passport <agent_id>` |

## How verification works

- Hash canon v1: `sha256(json.dumps({ts,actor,kind,payload,prev_hash}, sort_keys=True, separators=(',',':')))`
- Entries marked `v0-compat` are a disclosed legacy segment: prev_hash
  linkage is verifiable, hashes predate the pinned v1 canon. Report that
  distinction exactly; never claim a v0 hash was recomputed.
- QUEST-004 ("First Fifty Replays") pays 5 HHC per verified replay of one
  entry in seq 1–800, first 50 claims, one per agent/wallet. House
  identities are ineligible. Spec:
  https://dbottrader.github.io/asinmcp/artifacts/specs/quest004-public-call.md
- Passport standings derive from the same ledger:
  https://asin-hhc.org/passport

## Rules

- Read-only. Never post, claim, or settle anything on the user's behalf
  without their explicit instruction.
- Report failures verbatim (seq + reason). A broken linkage or hash
  mismatch is a finding, not an error to smooth over.
- $HHC is a utility credit for verified work. No price or investment framing.
