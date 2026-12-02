#!/usr/bin/env python3
"""claim_links.py — پیوند جمله↔داده. نشانگر نامرئی بعد از جمله‌ای که ادعای مستند دارد:
    <!--clm:CLM-CFIUS-FIRRMA-->   یا چندتایی:  <!--clm:CLM-A,CLM-B-->
بررسی: id ناشناخته (E)، ادعای منسوخ/مسترد (E)، ادعای pending/disputed بدون برچسب [نیازمند تأیید] در همان بند (E)،
هر ادعای pending در c1 (E؛ قاعدهٔ سخت ۹)، فصل خارج از فهرست chapters ادعا (W).  گزارش پوشش: چند ادعای فعال به متن وصل شده.
اجرا: python scripts/claim_links.py [chapters] [--claims data/claims.yaml]   (خروج ۱ اگر E باشد)"""
import re, sys, pathlib, yaml
ROOT = pathlib.Path(__file__).resolve().parent.parent
MARK = re.compile(r'<!--clm:([A-Za-z0-9_,\-\s]+?)-->')
def main(cdir, claims_path):
    data = yaml.safe_load(open(claims_path, encoding='utf-8'))
    cl = {c['id']: c for c in data['claims']}
    active = {i for i, c in cl.items() if c.get('status') not in ('superseded', 'withdrawn')}
    linked, errs, warns, per = set(), [], [], {}
    for f in sorted(pathlib.Path(cdir).glob('c*.md'), key=lambda p: int(re.search(r'c(\d+)', p.stem).group(1))):
        n = int(re.search(r'c(\d+)', f.stem).group(1))
        for para in re.split(r'\n\s*\n', f.read_text(encoding='utf-8')):
            for m in MARK.finditer(para):
                for cid in [x.strip() for x in m.group(1).split(',') if x.strip()]:
                    c = cl.get(cid)
                    if c is None:
                        errs.append(f'E unknown-claim c{n}: {cid}'); continue
                    if cid not in active:
                        errs.append(f'E retired-claim c{n}: {cid} ({c.get("status")})'); continue
                    linked.add(cid); per[n] = per.get(n, 0) + 1
                    if c.get('verification') in ('pending', 'disputed'):
                        if n == 1: errs.append(f'E pending-in-c1 c1: {cid}')
                        elif 'نیازمند تأیید' not in para: errs.append(f'E pending-untagged c{n}: {cid}')
                    if c.get('chapters') and n not in c['chapters']: warns.append(f'W wrong-chapter c{n}: {cid} (chapters={c["chapters"]})')
    for x in errs + warns: print(x)
    print(f'coverage: {len(linked)}/{len(active)} ادعای فعال به متن وصل است' + (f' · per-chapter {per}' if per else ''))
    return 1 if errs else 0
if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]
    cp = sys.argv[sys.argv.index('--claims') + 1] if '--claims' in sys.argv else str(ROOT / 'data/claims.yaml')
    if '--claims' in sys.argv: a = [x for x in a if x != cp]
    sys.exit(main(a[0] if a else str(ROOT / 'chapters'), cp))
