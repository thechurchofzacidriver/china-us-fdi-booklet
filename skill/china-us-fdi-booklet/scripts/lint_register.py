#!/usr/bin/env python3
"""lint_register.py — گیت‌های ماژول رجیستر (references/10-style-register-fa.md).
اجرا: python scripts/lint_register.py chapters [--verbose] ; خروجی 1 اگر 🔴 باشد.
v2.3: گیت‌های روایی N0 (قلاب/پل)، N1 (پروندهٔ واقعی)، N3 (تجویزناپذیری)، N4 (معیار-مقابل). STRICT_N=True پس از بازنویسی فصل‌ها."""
import re, sys, glob, pathlib, collections
REG = {1: 'L1', 2: 'L2', 7: 'L2', 8: 'L2', 9: 'L2', 10: 'L2', 11: 'L2', 13: 'L2', 14: 'L2'}   # بقیه L3؛ c0 معاف
LIM = {'L1': (30, 6), 'L2': (40, 8)}
BLACK = ['لازم به ذکر است', 'شایان ذکر است', 'قابل ذکر است', 'در این راستا', 'در این زمینه', 'در این خصوص', 'با توجه به موارد فوق',
         'همان‌طور که می‌دانیم', 'بر کسی پوشیده نیست', 'بدیهی است', 'می‌توان گفت', 'شاید ممکن است', 'احتمالاً ممکن است']
PM = 'فروردین اردیبهشت خرداد تیر مرداد شهریور مهر آبان آذر دی بهمن اسفند'.split()
GM = 'ژانویه فوریه مارس آوریل مه ژوئن ژوئیه اوت سپتامبر اکتبر نوامبر دسامبر'.split()
def body_paras(text):
    out = []; buf = []
    for l in text.split('\n'):
        if l.startswith(('[^', '|', '#', '<', '```', '>', '- ', '1.', '2.', '3.', '4.')) and not buf and False: pass
        if not l.strip():
            if buf: out.append(' '.join(buf)); buf = []
            continue
        if l.startswith(('[^', '|', '#', '<!--', '```', '<span')): 
            if buf: out.append(' '.join(buf)); buf = []
            continue
        buf.append(l.strip())
    if buf: out.append(' '.join(buf))
    return out
def clean(p): return re.sub(r'\[\^[\w-]+\]|\*\*|`|<[^>]+>', '', p)
def sentences(p): return [s for s in re.split(r'(?<=[.؟!؛])\s+|\s*—\s+(?=[^\s])', clean(p)) if len(s.split()) > 1]
STRICT_N = True    # N3 در همهٔ فصل‌ها صفر شد (R16)
NARR_CH = set(range(3, 14)); L3_CH = {3, 4, 5, 6, 12}; NPRES_CH = {7, 8, 9, 10, 11, 12, 13, 14}
IMP = re.compile(r'(?<![\w\u200c])[\u0600-\u06FF\u200c]+\s+(?:نکن|کن|نکنید|کنید)(?![\u0621-\u064A\u0671-\u06D3\u200c])')
BADW = ['قابل\u200cتقلید', 'الگوی قابل', 'درس طراحی', 'درس اول', 'درس دوم', 'درس سوم']
def narrative_checks(n, text, add):
    if n in NPRES_CH:   # N3 تجویزناپذیری (قاعدهٔ ۱۲)
        sev = '🔴' if STRICT_N else '🟡'
        for p in body_paras(text):
            for m in IMP.finditer(clean(p)): add('N3', sev, n, 'دستوری: ' + m.group(0))
            for b in BADW:
                if b in p: add('N3', sev, n, b)
    if n in (7, 14) and '<!--n:counter-->' not in text: add('N4', '🟡', n, 'آزمون معیار-مقابل نیست')
    if n not in NARR_CH: return
    for tag in ('hook', 'bridge'):
        if f'<!--n:{tag}-->' not in text: add('N0', '🟡', n, f'نشانگر {tag} نیست')
    m = re.search(r'<!--n:hook-->\s*\n(.+?)(?:\n\s*\n|\Z)', text, re.S)
    if m and len(clean(m.group(1)).split()) > 120: add('N0', '🟡', n, 'قلاب بیش از ۱۲۰ کلمه')
    parts = text.split('<!--n:case-->')[1:]
    lim = 1 if n in L3_CH else 3
    if not parts: add('N1', '🟡', n, 'پروندهٔ واقعی ندارد')
    if len(parts) > lim: add('N1', '🟡', n, f'{len(parts)} پرونده (سقف {lim})')
    for part in parts:
        b = re.match(r'\s*###\s*پروندهٔ واقعی[:：]?[^\n]*\n(.*?)(?=\n#{2,3} |\n<!--n:|\Z)', part, re.S)
        if not b: add('N1', '🔴', n, 'قالب «### پروندهٔ واقعی: …» نادرست'); continue
        body = b.group(1)
        if '[^c' not in body or 'clm:' not in body: add('N1', '🔴', n, 'پرونده بی‌پانوشت یا بی‌clm')
        if 'استنباط ما' not in body: add('N1', '🟡', n, 'پرونده بی «استنباط ما»')
        w = len(clean(body).split())
        if not 150 <= w <= 250: add('N1', '🟡', n, f'طول پرونده {w} کلمه')
def main(d, verbose):
    rows = []; cnt = collections.Counter(); det = collections.defaultdict(list)
    def add(g, sev, ch, msg): cnt[(g, sev)] += 1; det[(g, sev)].append(f'c{ch}: {msg[:90]}')
    for f in sorted(glob.glob(f'{d}/c*.md'), key=lambda x: int(re.search(r'c(\d+)\.md', x).group(1))):
        n = int(re.search(r'c(\d+)\.md', f).group(1))
        if n == 0: continue
        reg = REG.get(n, 'L3'); t = open(f, encoding='utf-8').read(); main_t = t.split('## منابع و پانوشت‌های فصل')[0]
        paras = body_paras(main_t)
        narrative_checks(n, main_t, add)
        # T1 حروف/ارقام عربی  (کل فایل)
        for m in re.finditer(r'[كي٠-٩]', t): add('T1', '🔴', n, t[max(0, m.start()-20):m.end()+10].replace('\n', ' '))
        # A7 ارز
        if 'ریال' in main_t and 'تومان' in main_t: add('A7', '🔴', n, 'ریال و تومان در یک فصل')
        # T2 رقم لاتین در بدنه
        for p in paras:
            q = re.sub(r'[A-Za-z][A-Za-z\.\-/]*[\s\-]*[0-9][0-9,\.\-–/]*|§\s*[0-9][0-9\.\(\)a-z]*|[0-9]+\s*[A-Za-z]+|[A-Za-z]+\s*[0-9]+|\[\^[\w-]+\]|https?://\S+|20\d\d|19\d\d', '', p)
            for m in re.finditer(r'(?<![\w۰-۹])[0-9]+(?![\w])', q): add('T2', '🟡', n, p[:60])
        # A8 تاریخ بی‌تقویم
        for m in re.finditer(r'(%s)\s+(20\d\d)' % '|'.join(PM), main_t): add('A8', '🟡', n, m.group(0))
        for m in re.finditer(r'(%s)\s+(1[34]\d\d)' % '|'.join(GM), main_t): add('A8', '🟡', n, m.group(0))
        if reg == 'L3': continue
        mx_s, mx_p = LIM[reg]
        # A6 پرانتز تعریف تکراری
        seen = collections.Counter(re.findall(r'\(([A-Z][A-Za-z/\-]{1,12})\)', main_t))
        for k, v in seen.items():
            if v > 1: add('A6', '🟡', n, f'({k}) ×{v}')
        for p in paras:
            if re.match(r'^\*{0,2}\d+\.|^\*\*', p) is None and p.count('|') > 3: continue
            ss = sentences(p)
            if len(ss) > mx_p: add('A2', '🟡', n, f'{len(ss)} جمله: ' + clean(p)[:40])
            for s in ss:
                w = len(s.split())
                if w > mx_s: add('A1', '🟡', n, f'{w} کلمه: ' + s[:40])
            for b in BLACK:
                if b in p: add('A3', '🔴', n, b)
            if 'به‌نظر می‌رسد' in p and 'استنباط' not in p and 'نیازمند تأیید' not in p: add('A3', '🔴', n, 'به‌نظر می‌رسد بی‌برچسب')
            if 'استنباط' in p:
                for s in sentences(p):
                    if 'استنباط' in s and re.search(r'\[\^', ' '.join(p.split(s)[:1]) + s) and False: pass
            if reg == 'L1':
                if re.search(r'فصل\s*[۰-۹]+|رجوع به|ر\.ک', p): add('A5', '🔴', n, re.search(r'.{0,25}(فصل\s*[۰-۹]+|رجوع به|ر\.ک).{0,10}', p).group(0))
                if re.search(r'[۰-۹]{2,}|درصد|دلار', clean(p)) and '[^' not in p and not p.startswith('|'): add('A4', '🔴', n, clean(p)[:60])
        # A9 استنباط + ارجاع منبع در یک جمله
        if reg != 'L3':
            for s in re.split(r'(?<=[.؟!؛])(?:\[\^[\w-]+\])*\s+', main_t):
                if '**استنباط ما' in s and re.search(r'\[\^c\d+-\d+\]', s): add('A9', '🟡', n, s[:70].replace('\n', ' '))
    gates = sorted({g for g, _ in cnt}); print(f'{"گیت":<5}{"شدت":<4}{"تعداد":>6}')
    for (g, s), v in sorted(cnt.items()): print(f'{g:<5}{s:<4}{v:>6}')
    if verbose:
        for k, v in det.items():
            print('\n##', k)
            for x in v[:25]: print('  ', x)
    red = sum(v for (g, s), v in cnt.items() if s == '🔴'); print('\n🔴 blockers:', red); return 1 if red else 0
if __name__ == '__main__': sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else 'chapters', '--verbose' in sys.argv))
