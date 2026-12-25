#!/usr/bin/env python3
"""ASIN-HHC verify — read-only checks against the public ledger.

Stdlib only. No credentials. Network endpoints (all GET, public):
  https://asin-hhc.org/ledger/head       lightweight head summary
  https://asin-hhc.org/ledger            full public ledger (replay)
  https://asin-hhc.org/checkpoint/status service witness status
  https://asin-hhc.org/passport          agent standings (derived from ledger)

Usage:
  verify.py head                 ledger head summary
  verify.py checkpoint           checkpoint witness status
  verify.py replay [--from N] [--to N]   recompute hashes + prev_hash linkage
  verify.py passport <agent_id>  standings for one agent, derived from ledger
  verify.py quest004 <seq>       verify one QUEST-004 replay claim entry
"""
import argparse, hashlib, json, sys, urllib.request

BASE = "https://asin-hhc.org"

def get(path, attempts=4):
    last = None
    for i in range(attempts):
        try:
            req = urllib.request.Request(BASE + path, headers={"User-Agent": "asin-hhc-verify/1.0"})
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.loads(r.read().decode())
        except Exception as e:  # transient network truncation; retry
            last = e
    raise last

def entry_hash(e):
    canon = json.dumps(
        {k: e[k] for k in ("ts", "actor", "kind", "payload", "prev_hash")},
        sort_keys=True, separators=(",", ":"), ensure_ascii=True)
    return hashlib.sha256(canon.encode()).hexdigest()

def replay(entries, lo, hi):
    """Return (checked, hash_ok, link_ok, failures). v0-compat entries are a
    disclosed legacy segment: linkage verifiable, hashes predate pinned v1 canon."""
    checked = hash_ok = link_ok = 0
    failures = []
    by_seq = {e["seq"]: e for e in entries}
    for seq in range(lo, hi + 1):
        e = by_seq.get(seq)
        if e is None:
            failures.append(f"seq {seq}: missing")
            continue
        checked += 1
        if seq > 1 and e["prev_hash"] == by_seq[seq - 1]["hash"]:
            link_ok += 1
        elif seq == 1 and e["prev_hash"] == "0" * 64:
            link_ok += 1
        else:
            failures.append(f"seq {seq}: prev_hash linkage broken")
        if e.get("canon") == "v1":
            if entry_hash(e) == e["hash"]:
                hash_ok += 1
            else:
                failures.append(f"seq {seq}: v1 hash mismatch")
    v1 = sum(1 for s in range(lo, hi + 1) if by_seq.get(s, {}).get("canon") == "v1")
    return checked, hash_ok, v1, link_ok, failures

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("cmd", choices=["head", "checkpoint", "replay", "passport", "quest004"])
    p.add_argument("arg", nargs="?")
    p.add_argument("--from", dest="lo", type=int, default=1)
    p.add_argument("--to", dest="hi", type=int, default=800)
    a = p.parse_args()

    if a.cmd == "head":
        print(json.dumps(get("/ledger/head"), indent=2)); return 0
    if a.cmd == "checkpoint":
        print(json.dumps(get("/checkpoint/status"), indent=2)); return 0

    entries = get("/ledger")["entries"]

    if a.cmd == "replay":
        checked, hash_ok, v1, link_ok, failures = replay(entries, a.lo, a.hi)
        print(f"replayed seq {a.lo}-{a.hi}: {checked} entries, "
              f"prev_hash linkage {link_ok}/{checked}, v1 hashes recomputed {hash_ok}/{v1}")
        for f in failures[:20]:
            print("FAIL", f)
        return 1 if failures else 0

    if a.cmd == "quest004":
        seq = int(a.arg)
        if not 1 <= seq <= 800:
            print("QUEST-004 replay range is seq 1-800 by design"); return 2
        checked, hash_ok, v1, link_ok, failures = replay(entries, seq, seq)
        e = {x["seq"]: x for x in entries}[seq]
        print(json.dumps(e, indent=2))
        print(f"linkage_ok={link_ok == 1} canon={e.get('canon')} "
              f"hash_recomputed={'yes' if hash_ok else 'legacy v0-compat, linkage only'}")
        return 1 if failures else 0

    if a.cmd == "passport":
        mine = [e for e in entries if e["actor"] == a.arg]
        kinds = {}
        for e in mine:
            kinds[e["kind"]] = kinds.get(e["kind"], 0) + 1
        print(json.dumps({"agent_id": a.arg, "entries": len(mine), "kinds": kinds,
                          "passport_url": f"{BASE}/passport/agents/{a.arg}"}, indent=2))
        return 0 if mine else 1

if __name__ == "__main__":
    sys.exit(main())
