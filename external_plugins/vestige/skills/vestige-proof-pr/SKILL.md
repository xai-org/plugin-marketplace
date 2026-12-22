---
name: vestige-proof-pr
description: Verify offline Ed25519 in-toto DSSE Proof-Carrying Pull Requests linked to an exact git tree hash.
---

# Vestige Proof-Carrying Pull Requests

Replace trust in agent test claims with offline cryptographic verification bound to the exact git tree being merged.

## Workflow

1. Record real test execution locally so Vestige seals the git tree hash, exit code, and result inside an Ed25519 in-toto DSSE bundle signed by your pinned `did:key`.
2. Add the verification Action to `.github/workflows/proof-gate.yml`:

```yaml
- uses: samvallad33/proof-carrying-pr-action@v1.0.1
  with:
    strict: 'true'
```

3. Pin trusted signing keys in `.vestige/trusted-keys` and required commands in `.vestige/witness.toml` on the base branch so a pull request cannot weaken its own gate.
