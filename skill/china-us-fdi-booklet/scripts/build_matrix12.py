#!/usr/bin/env python3
"""ماتریس دوازده‌محوری: جدول عریض c7 §7.2 را به دادهٔ ساختاریافته (data/matrix12.json) و به بلوک‌های خوانا (هر محور یک بلوک) تبدیل می‌کند.
اجرا: python scripts/build_matrix12.py --extract   (یک‌بار: جدول c7 → json؛ فقط اگر جدول در c7 باشد)
      python scripts/build_matrix12.py --md        (بلوک‌های خوانا برای پیوست c15 → stdout)
      python scripts/build_matrix12.py --inject    (بلوک‌ها را میان نشانگرهای <!--matrix12:start/end--> در c15 می‌نویسد)"""
import re, sys, json, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
J = R/'data'/'matrix12.json'
SHORT = ['CFIUS (آمریکا، ورودی)', 'OISP/COINS (آمریکا، خروجی)', 'چین، خروجی', 'چین، ورودی']

def extract():
    t = (R/'chapters/c7.md').read_text(encoding='utf-8')
    rows = [l for l in t.splitlines() if re.match(r'\|\s*(\d+|[۰-۹]+)\.\s', l)]
    axes = []
    for l in rows:
        c = [x.strip() for x in l.strip().strip('|').split('|')]
        m = re.match(r'([۰-۹\d]+)\.\s*(.+)', c[0]); assert len(c) == 5, l[:60]
        axes.append({'n': m.group(1), 'axis': m.group(2), 'cells': dict(zip(SHORT, c[1:]))})
    J.write_text(json.dumps({'columns': SHORT, 'axes': axes}, ensure_ascii=False, indent=1), encoding='utf-8')
    print('axes', len(axes))

def md():
    d = json.loads(J.read_text(encoding='utf-8')); out = []
    for a in d['axes']:
        out.append(f"**{a['n']}. {a['axis']}**\n")
        out += [f"- {k}: {v}" for k, v in a['cells'].items()]
        out.append('')
    return '\n'.join(out)

def inject():
    p = R/'chapters/c15.md'; t = p.read_text(encoding='utf-8')
    s, e = '<!--matrix12:start-->', '<!--matrix12:end-->'
    i, j = t.index(s) + len(s), t.index(e)
    p.write_text(t[:i] + '\n\n' + md() + '\n' + t[j:], encoding='utf-8')

if __name__ == '__main__':
    a = sys.argv[1:]
    if '--extract' in a: extract()
    elif '--inject' in a: inject()
    else: print(md())
