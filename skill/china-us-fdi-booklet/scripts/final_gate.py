#!/usr/bin/env python3
"""final_gate.py — دروازهٔ تحویل (P5): همهٔ بررسی‌ها یک‌جا؛ خروج ۱ اگر هر کدام رد شود.
  ۱ validate_facts (طرح داده، کهنگی، pending مسدودکننده، conflict/confirmed-gap)   ۲ lint_register (0 🔴)
  ۳ lint_lang (E)   ۴ claim_links (E)   ۵ check_endnotes   ۶ lint_report (FAIL)
  ۷ برچسب «نیازمند تأیید»: c1 باید ۰ داشته باشد؛ با --strict-tags در هیچ فصلی نباید بماند.
اجرا: python scripts/final_gate.py [--chapters chapters] [--strict-tags]"""
import re, sys, subprocess, pathlib
R = pathlib.Path(__file__).resolve().parent.parent; S = R / 'scripts'
cd = sys.argv[sys.argv.index('--chapters') + 1] if '--chapters' in sys.argv else str(R / 'chapters')
def run(name, *a):
    p = subprocess.run([sys.executable, str(S / name), *a], capture_output=True, text=True, cwd=R)
    return p.returncode, p.stdout + p.stderr
steps = [('validate_facts', ('validate_facts.py',)), ('lint_register', ('lint_register.py', cd)), ('lint_lang', ('lint_lang.py',)),
         ('claim_links', ('claim_links.py', cd)), ('check_endnotes', ('check_endnotes.py', cd)), ('lint_report', ('lint_report.py', cd))]
bad = []
for nm, a in steps:
    rc, out = run(*a); print(('✓ ' if rc == 0 else '✗ ') + nm)
    if rc: bad.append(nm); print('   ' + '\n   '.join([l for l in out.splitlines() if l.strip()][-6:]))
tags = {}
for f in sorted(pathlib.Path(cd).glob('c*.md')):
    n = int(re.search(r'c(\d+)', f.stem).group(1)); k = f.read_text(encoding='utf-8').count('نیازمند تأیید')
    if k: tags[n] = k
t1 = tags.get(1, 0); strict = '--strict-tags' in sys.argv
ok = (t1 == 0) and (not strict or not tags)
print(('✓ ' if ok else '✗ ') + f'tags «نیازمند تأیید»: {tags or "none"}' + ('' if ok else '  ← c1 باید بی‌برچسب باشد' if t1 else '  ← --strict-tags'))
if not ok: bad.append('tags')
print('\nنتیجه:', 'FAIL → ' + ', '.join(bad) if bad else 'PASS'); sys.exit(1 if bad else 0)
