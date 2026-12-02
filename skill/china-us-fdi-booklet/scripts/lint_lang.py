#!/usr/bin/env python3
"""lint_lang.py — پاکی زبانی؛ فصل‌ها و مراجع و *داده‌ها* (YAML) را می‌گیرد.
E: حروف بیگانهٔ غیرچینی (سیریلیک، یونانی، عبری، هانگول، کانا…)، ي/ك عربی، ارقام عربی-هندی.
W: چینی لخت در نثر (بیرون از 《》 و پرانتز؛ c14/c15 فهرست منبع‌اند و معاف)، «می رود» بی‌نیم‌فاصله، «کتاب ها» جدا.
اجرا: python scripts/lint_lang.py [root] (root شامل chapters/ references/ data/ است؛ برای فیکسچر: root=tests/clean)"""
import re, sys, pathlib
FOREIGN = re.compile('[\u0370-\u03FF\u0400-\u04FF\u0590-\u05FF\u0E00-\u0E7F\u3040-\u30FF\uAC00-\uD7AF]')
ARAB = re.compile('[كي٠-٩]'); CJK = re.compile('[\u4E00-\u9FFF]+')
def ctx(t, m): return t[max(0, m.start()-15):m.end()+10].replace('\n', ' ')
def main(root):
    root = pathlib.Path(root); E = W = 0; files = []
    for sub, pat in (('chapters', '*.md'), ('references', '*.md'), ('data', '*.yaml'), ('data/base', '*.yaml'), ('data/patches', '*.yaml'), ('chapters/patches', '*.md')):
        files += sorted((root / sub).glob(pat))
    for f in files:
        t = f.read_text(encoding='utf-8'); rel = f.relative_to(root)
        for rx, code in ((FOREIGN, 'foreign-script'), (ARAB, 'arabic-letters')):
            if code == 'arabic-letters' and f.name.startswith('10') and f.parent.name == 'references': continue  # خودِ قاعده را مثال می‌زند
            for m in rx.finditer(t): print(f'E {code} {rel}: …{ctx(t, m)}…'); E += 1
        if f.parent.name == 'chapters' and f.stem not in ('c14', 'c15'):
            body = t.split('## منابع و پانوشت‌های فصل')[0]
            body = re.sub(r'<!--.*?-->|《[^》]*》|\([^)]*\)|（[^）]*）|^\[\^.*$', '', body, flags=re.M | re.S)
            for m in CJK.finditer(body): print(f'W bare-cjk {rel}: …{ctx(body, m)}…'); W += 1
            for m in re.finditer(r'(?<![\u200c\w])(ن?می) (?=[\u0600-\u06FF]{2,})', body): print(f'W zwnj-mi {rel}: …{ctx(body, m)}…'); W += 1
            for m in re.finditer(r'(?<=[\u0600-\u06FF]) ها(?![\u0600-\u06FF])', body): print(f'W zwnj-ha {rel}: …{ctx(body, m)}…'); W += 1
    print(f'lint_lang: E={E} W={W} ({len(files)} فایل)'); return 1 if E else 0
if __name__ == '__main__': sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else str(pathlib.Path(__file__).resolve().parent.parent)))
