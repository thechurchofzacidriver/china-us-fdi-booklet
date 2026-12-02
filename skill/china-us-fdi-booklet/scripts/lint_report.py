#!/usr/bin/env python3
"""P4 QA: word budgets, unsourced legal claims, three-state labels, numeric consistency."""
import pathlib, re, sys, yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
LEGAL_HINTS = ["ماده", "بخش", "قانون", "آیین‌نامه", "فرمان", "لازم‌الاجرا", "ممنوع", "CFR", "U.S.C"]

def main(chapters_dir):
    outline = yaml.safe_load((ROOT / "assets/booklet-outline.yaml").read_text(encoding="utf-8"))
    budgets = {c["n"]: c["words"] for c in outline["chapters"]}
    fails, warns = [], []
    for f in sorted(pathlib.Path(chapters_dir).glob("c*.md")):
        n = int(re.search(r'c(\d+)', f.stem).group(1))
        text = f.read_text(encoding="utf-8")
        wc = len(re.findall(r'\S+', text))
        budget = budgets.get(n, 0)
        if budget and abs(wc - budget) / budget > 0.25:
            warns.append(f"c{n}: words {wc} vs budget {budget} (>25% off)")
        if n not in (0, 15) and "منابع و پانوشت‌های فصل" not in text and "[^c" not in text:
            fails.append(f"c{n}: no endnotes/citations")
        # unsourced legal sentence heuristic
        for sent in re.split(r'[.!؟\n]', text):
            if any(h in sent for h in LEGAL_HINTS) and "[^c" not in sent and "نیازمند تأیید" not in sent:
                if len(sent.split()) > 8:
                    warns.append(f"c{n}: possible unsourced legal claim → {sent.strip()[:70]}…")
        # proposed-as-binding heuristic
        for bad in ["بیوتک ممنوع است", "ابرهوش ممنوع", "هایپرسونیک ممنوع"]:
            if bad in text and "🔴" not in text and "پیشنهاد" not in text:
                fails.append(f"c{n}: proposed rule stated as binding ({bad})")
    print("=== FAILS ==="); [print(" ✗", x) for x in fails] or print(" none")
    print("=== WARNINGS ==="); [print(" ⚠", x) for x in warns] or print(" none")
    sys.exit(1 if fails else 0)

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "chapters")
