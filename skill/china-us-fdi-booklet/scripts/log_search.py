#!/usr/bin/env python3
"""log_search.py CLM-ID "پرس‌وجو" "منابع" "نتیجه" — یک ردیف به data/search-log.yaml می‌افزاید (تاریخ امروز)."""
import sys, datetime, pathlib, yaml
P = pathlib.Path(__file__).resolve().parent.parent / 'data/search-log.yaml'
if len(sys.argv) != 5: sys.exit(__doc__)
d = yaml.safe_load(P.read_text(encoding='utf-8')) or {}
d.setdefault('searches', []) or d.update(searches=[])
d['searches'].append(dict(date=datetime.date.today().isoformat(), claim_id=sys.argv[1], query=sys.argv[2], sources=sys.argv[3], result=sys.argv[4]))
head = ''.join(l for l in P.read_text(encoding='utf-8').splitlines(True) if l.startswith('#'))
P.write_text(head + yaml.safe_dump(d, allow_unicode=True, sort_keys=False, width=100), encoding='utf-8'); print('logged', sys.argv[1])
