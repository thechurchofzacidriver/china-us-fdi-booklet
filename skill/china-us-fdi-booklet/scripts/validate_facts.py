#!/usr/bin/env python3
"""P0 gate: schema + dates + citation completeness + staleness + pending flags."""
import sys, datetime, pathlib, yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
STATUS = {"in_force", "adopted_pending", "proposed"}
VERIF = {"pending", "verified", "disputed", "confirmed-gap", "conflict"}

def load(name):
    with open(DATA / name, encoding="utf-8") as f:
        return yaml.safe_load(f)

def main():
    errors, warnings = [], []
    claims = load("claims.yaml")
    regimes = load("regimes.yaml")
    snap = datetime.date.fromisoformat(claims["snapshot_date"])
    age = (datetime.date.today() - snap).days
    if age > claims.get("staleness_gate_days", 30):
        errors.append(f"STALENESS: snapshot {snap} is {age} days old → run P0 refresh.")

    claim_ids = {c["id"] for c in claims["claims"]}
    def opt(name):
        pth = DATA / name
        return (yaml.safe_load(open(pth, encoding="utf-8")) or {}) if pth.exists() else {}
    conflict_ids = {x["id"] for x in opt("conflicts.yaml").get("conflicts") or []}
    searched = {x.get("claim_id") for x in opt("search-log.yaml").get("searches") or []}
    blocking_pending = []
    for c in claims["claims"]:
        if c.get("status") in ("superseded", "withdrawn"):
            continue  # claimهای منسوخ/مسترد gate را نمی‌بندند
        req = ["id", "claim_fa", "tier", "confidence", "verification", "chapters"]
        if c.get("verification") == "pending":
            req.append("verify_action")
        for field in req:
            if field not in c:
                errors.append(f"claim {c.get('id','?')} missing field {field}")
        if c.get("verification") not in VERIF:
            errors.append(f"claim {c['id']} bad verification value")
        if c.get("verification") == "pending":
            warnings.append(f"PENDING: {c['id']} — {c.get('verify_action') or c.get('note','—')}")
            if c.get("blocking"):
                blocking_pending.append(c["id"])
        if c.get("verification") == "conflict" and c.get("conflict_id") not in conflict_ids:
            errors.append(f"claim {c['id']} conflict without conflict_id in data/conflicts.yaml")
        if c.get("verification") == "confirmed-gap" and c["id"] not in searched:
            errors.append(f"claim {c['id']} confirmed-gap but no entry in data/search-log.yaml")
        if c.get("verification") == "verified" and not (c.get("source_url") or c.get("source_urls")):
            errors.append(f"claim {c['id']} verified but no source_url")

    for r in regimes["regimes"]:
        if r.get("status") not in STATUS:
            errors.append(f"regime {r['id']} bad status {r.get('status')}")
        for cid in r.get("claim_ids", []):
            if cid not in claim_ids:
                errors.append(f"regime {r['id']} references unknown claim {cid}")
        if r.get("confidence") in ("medium", "low") and r.get("verified_on") is None:
            warnings.append(f"regime {r['id']} unverified (confidence={r['confidence']})")

    print("=== ERRORS ===");  [print(" ✗", e) for e in errors] or print(" none")
    print("=== WARNINGS ==="); [print(" ⚠", w) for w in warnings] or print(" none")
    if blocking_pending:
        print("\n⛔ BLOCKING PENDING (booklet must NOT publish):", ", ".join(blocking_pending))
    sys.exit(1 if errors or blocking_pending else 0)

if __name__ == "__main__":
    main()
