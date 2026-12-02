#!/usr/bin/env python3
"""ساخت صفحهٔ وب چندنمایی (فهرست، مسیر خوانش، قبلی/بعدی/بازگشت، منابع جمع‌شونده) از chapters/*.md.
اجرا: python scripts/build_html.py [--out book.html]   (قالب: assets/templates/book-shell.html)"""
import re, sys, json, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from assemble import localize_footnotes
R = pathlib.Path(__file__).resolve().parent.parent
out = sys.argv[sys.argv.index('--out') + 1] if '--out' in sys.argv else 'china-us-fdi-booklet.html'
head = (R/'assets/templates/front-matter.md').read_text(encoding='utf-8') if (R/'assets/templates/front-matter.md').exists() else '# گزارش\n'
parts = [head.rstrip() + '\n\n---\n']
for n in range(16):
    t = (R/f'chapters/c{n}.md').read_text(encoding='utf-8').replace('<!--matrix12:web-->', '<div id="m12"></div>')
    t = re.sub(r'<!--.*?-->\n?', '', t, flags=re.S)
    parts.append(localize_footnotes(t, n).strip())
md = '\n\n\n<div style="page-break-after: always;"></div>\n\n\n'.join(parts)
tpl = (R/'assets/templates/book-shell.html').read_text(encoding='utf-8')
m12 = (R/'data/matrix12.json').read_text(encoding='utf-8')
import base64
V = R/'assets/vendor'
font = base64.b64encode((V/'Vazirmatn.woff2').read_bytes()).decode()
tpl = tpl.replace('@@FONT_FACE@@', "@font-face{font-family:'Vazirmatn';src:url(data:font/woff2;base64,%s) format('woff2');font-weight:100 900;font-display:swap}" % font)
tpl = tpl.replace('@@VENDOR_MARKED@@', (V/'marked.min.js').read_text(encoding='utf-8').replace('</script','<\\/script'))
tpl = tpl.replace('@@VENDOR_CHART@@', (V/'chart.min.js').read_text(encoding='utf-8').replace('</script','<\\/script'))
tpl = tpl.replace('"@@MATRIX12@@"', m12)
open(out, 'w', encoding='utf-8').write(tpl.replace('"@@RAW_MD@@"', json.dumps(md, ensure_ascii=False).replace('</', '<\\/')))
print('wrote', out, len(md), 'chars')
