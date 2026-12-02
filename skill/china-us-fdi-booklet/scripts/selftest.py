#!/usr/bin/env python3
"""selftest.py — خودآزمون ابزارها؛ خروج ۰ = همه سالم.  python scripts/selftest.py"""
import subprocess, sys, re, pathlib
R = pathlib.Path(__file__).resolve().parent.parent; fails = []
def run(*a):
    p = subprocess.run([sys.executable, *map(str, a)], capture_output=True, text=True, cwd=R); return p.returncode, p.stdout + p.stderr
def check(name, cond):
    print(('ok   ' if cond else 'FAIL ') + name)
    if not cond: fails.append(name)
rc, _ = run('scripts/validate_facts.py'); check('validate_facts روی داده‌ی واقعی', rc == 0)
rc, _ = run('scripts/final_gate.py'); check('final_gate روی کتاب واقعی', rc == 0)
C, D = 'tests/clean', 'tests/defects'
rc, out = run('scripts/claim_links.py', f'{C}/chapters', '--claims', f'{C}/data/claims.yaml'); check('claim_links: نمونهٔ سالم', rc == 0)
rc, out = run('scripts/claim_links.py', f'{D}/chapters', '--claims', f'{D}/data/claims.yaml')
codes = set(re.findall(r'^E (\S+)', out, re.M)); check('claim_links: unknown-claim و pending-untagged گرفته شد ' + str({'unknown-claim', 'pending-untagged'} - codes), rc == 1 and {'unknown-claim', 'pending-untagged'} <= codes)
rc, out = run('scripts/check_endnotes.py', f'{C}/chapters'); check('check_endnotes: نمونهٔ سالم', rc == 0)
rc, out = run('scripts/check_endnotes.py', f'{D}/chapters'); codes = set(re.findall(r'^E (\S+)', out, re.M)); check('check_endnotes: orphan و dangling', rc == 1 and {'orphan-endnote', 'dangling-ref'} <= codes)
rc, out = run('scripts/lint_lang.py', C); check('lint_lang: نمونهٔ سالم', rc == 0)
rc, out = run('scripts/lint_lang.py', D); codes = set(re.findall(r'^[EW] (\S+)', out, re.M)); want = {'foreign-script', 'arabic-letters', 'zwnj-mi', 'zwnj-ha'}
check('lint_lang: همهٔ عیب‌ها گرفته شد ' + str(sorted(want - codes)), rc == 1 and want <= codes)
rc, out = run('scripts/final_gate.py', '--chapters', f'{D}/chapters'); check('final_gate: فصل معیوب رد می‌شود', rc == 1)
print('نتیجه:', 'FAIL' if fails else 'PASS'); sys.exit(1 if fails else 0)
