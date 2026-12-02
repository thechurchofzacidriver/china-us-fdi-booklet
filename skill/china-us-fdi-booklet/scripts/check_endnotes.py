#!/usr/bin/env python3
"""check_endnotes.py — پانوشت یتیم (تعریف بی‌ارجاع؛ در مونتاژ ناپدید می‌شود) و ارجاع معلق (بی‌تعریف). جایگزین snippet قدیمی lint.
اجرا: python scripts/check_endnotes.py [chapters]   (خروج ۱ اگر E باشد)"""
import re, sys, pathlib
def main(d):
    bad = 0
    for f in sorted(pathlib.Path(d).glob('c*.md')):
        n = int(re.search(r'c(\d+)', f.stem).group(1)); t = f.read_text(encoding='utf-8')
        defs = set(re.findall(r'^\[\^(c%d-\d+)\]:' % n, t, re.M)); refs = set(re.findall(r'\[\^(c%d-\d+)\](?!:)' % n, t))
        for k in sorted(defs - refs): print(f'E orphan-endnote c{n}: {k}'); bad += 1
        for k in sorted(refs - defs): print(f'E dangling-ref c{n}: {k}'); bad += 1
    print('endnotes:', 'FAIL' if bad else 'ok'); return 1 if bad else 0
if __name__ == '__main__': sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else str(pathlib.Path(__file__).resolve().parent.parent / 'chapters')))
