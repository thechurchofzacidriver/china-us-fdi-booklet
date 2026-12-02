#!/usr/bin/env python3
"""What changed between two snapshots (regimes + claims). Usage: diff_snapshot.py old_dir new_dir"""
import sys, pathlib, yaml

def load(d, n):
    p = pathlib.Path(d) / n
    return yaml.safe_load(p.read_text(encoding="utf-8")) if p.exists() else {}

def index(regimes): return {r["id"]: r for r in regimes.get("regimes", [])}

def main(old, new):
    ro, rn = index(load(old, "regimes.yaml")), index(load(new, "regimes.yaml"))
    print("=== REGIME CHANGES ===")
    for rid in sorted(set(ro) | set(rn)):
        if rid not in ro: print(f" + added {rid}"); continue
        if rid not in rn: print(f" - removed {rid}"); continue
        for k in set(ro[rid]) | set(rn[rid]):
            if ro[rid].get(k) != rn[rid].get(k):
                print(f" ~ {rid}.{k}: {ro[rid].get(k)} → {rn[rid].get(k)}")
    co = {c["id"]: c for c in load(old, "claims.yaml").get("claims", [])}
    cn = {c["id"]: c for c in load(new, "claims.yaml").get("claims", [])}
    print("=== CLAIM VERIFICATION CHANGES ===")
    for cid in sorted(set(co) | set(cn)):
        a, b = co.get(cid, {}), cn.get(cid, {})
        if a.get("verification") != b.get("verification") or a.get("confidence") != b.get("confidence"):
            print(f" ~ {cid}: {a.get('verification')}/{a.get('confidence')} → {b.get('verification')}/{b.get('confidence')}")

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
