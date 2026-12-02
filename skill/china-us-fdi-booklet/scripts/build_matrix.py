#!/usr/bin/env python3
"""Deterministic tables + fact pack from data/*.yaml. Model never re-types numbers."""
import argparse, pathlib, yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
def load(n):
    with open(ROOT / "data" / n, encoding="utf-8") as f: return yaml.safe_load(f)

ICON = {"in_force": "🟢", "adopted_pending": "🟡", "proposed": "🔴"}
AXES = [
    ("مبنای دامنه", "scope_basis"), ("منطق بخش", "sector_logic"),
    ("سازوکار", "mechanism"), ("استاندارد", "standard"),
    ("فراسرزمینی", "extraterritorial"), ("look-through", "look_through"),
    ("شفافیت", "transparency"),
]

def matrix():
    regs = load("regimes.yaml")["regimes"]
    cols = [r for r in regs if r["id"] in
            ("US-INBOUND-CFIUS", "US-OUTBOUND-OISP", "CN-OUTBOUND-NDRC-NEW", "CN-INBOUND-FIL")]
    head = "| محور | " + " | ".join(f"{c['name_fa']} {ICON[c['status']]}" for c in cols) + " |"
    sep = "|---" * (len(cols) + 1) + "|"
    rows = [head, sep]
    for label, key in AXES:
        cells = [str(c.get(key, "—")) for c in cols]
        rows.append(f"| {label} | " + " | ".join(cells) + " |")
    return "\n".join(rows)

def fact_pack():
    regs = load("regimes.yaml")["regimes"]
    thr = load("thresholds.yaml")["thresholds"]
    ev = load("events.yaml")["events"]
    lines = ["# FACT PACK (auto-generated; do not hand-edit numbers)"]
    for r in regs:
        lines.append(f"- {r['name_fa']} | {ICON[r['status']]} {r['status']} | {', '.join(r.get('legal_basis',[]))}")
    lines.append("\n## thresholds")
    for t in thr:
        v = t.get("value", t.get("values"))
        lines.append(f"- {t['id']}: {v} {t.get('unit','')} (verify={t.get('verify')})")
    lines.append("\n## watchlist")
    for e in ev:
        lines.append(f"- {e['date']}: {e['event_fa']} → {e['action']}")
    return "\n".join(lines)

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--fact-pack", action="store_true")
    ap.add_argument("--out", default=None)
    a = ap.parse_args()
    text = fact_pack() if a.fact_pack else matrix()
    if a.out:
        pathlib.Path(a.out).write_text(text, encoding="utf-8")
    else:
        print(text)
