#!/usr/bin/env python3
"""نسخهٔ کامل‌تر: regimes + adjacent_regimes + claims + thresholds + events + errata."""
import sys, pathlib, yaml

def load(d, n):
    p = pathlib.Path(d) / n
    return yaml.safe_load(p.read_text(encoding="utf-8")) if p.exists() else {}

def idx(obj, key, idkey="id"):
    return {r[idkey]: r for r in obj.get(key, []) or []}

def diff_list(old, new, key, label, idkey="id"):
    a, b = idx(old, key, idkey), idx(new, key, idkey)
    print(f"=== {label} ===")
    if not (set(a) | set(b)): print(" (empty)"); return
    for rid in sorted(set(a) | set(b), key=str):
        if rid not in a: print(f" + added {rid}"); continue
        if rid not in b: print(f" - removed {rid}  [یتیم؟ supersede ثبت شده؟]"); continue
        for k in sorted(set(a[rid]) | set(b[rid]), key=str):
            if a[rid].get(k) != b[rid].get(k):
                print(f" ~ {rid}.{k}: {a[rid].get(k)} -> {b[rid].get(k)}")

def main(old, new):
    for fname, key, label in [
        ("regimes.yaml", "regimes", "REGIMES"),
        ("regimes.yaml", "adjacent_regimes", "ADJACENT REGIMES"),
        ("thresholds.yaml", "thresholds", "THRESHOLDS"),
        ("events.yaml", "events", "EVENTS"),
    ]:
        diff_list(load(old, fname), load(new, fname), key, label)
    co, cn = load(old, "claims.yaml"), load(new, "claims.yaml")
    diff_list(co, cn, "claims", "CLAIMS (all fields)")
    ea = {e["id"] for e in co.get("errata", []) or []}
    eb = {e["id"] for e in cn.get("errata", []) or []}
    print("=== ERRATA ADDED ==="); print(" " + (", ".join(sorted(eb - ea)) or "none"))
    print("=== DUPLICATE IDS ===")
    for fname, key in [("claims.yaml","claims"), ("thresholds.yaml","thresholds")]:
        ids = [r["id"] for r in load(new, fname).get(key, []) or []]
        dup = {i for i in ids if ids.count(i) > 1}
        print(f" {fname}: {sorted(dup) or 'none'}")

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
