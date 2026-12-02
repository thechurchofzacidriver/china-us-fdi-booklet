#!/usr/bin/env python3
"""اعمال وصله‌های data/patches/*.yaml به‌ترتیب زمانی روی data/*.yaml (idempotent از روی منبع پایه).
اجرا:  python scripts/apply_patches.py [--base-dir DIR]   → data/*.yaml را در جا به‌روز و data/errata.yaml می‌سازد.
ترتیب زمانی = ترتیب ظهور در فایل منبع: round2 → round3 → round4 → final → round5-fixes → round6 → round8 → round9
(round5/round7 فقط یادداشت/اصلاح متن‌اند؛ round7 و round5-fixes.text_fix در apply_text_fixes.py می‌آیند)."""
import sys, pathlib, copy, yaml
ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA, PATCH = ROOT/'data', ROOT/'data'/'patches'
ORDER = ['patch-round2','patch-round3','patch-round4','final-patch','patch-round5-fixes',
         'patch-round6-endnotes','patch-round8-verified','patch-round9-titleviii']
ld = lambda p: yaml.safe_load(open(p, encoding='utf-8'))
def dump(o, p): open(p,'w',encoding='utf-8').write(yaml.safe_dump(o, allow_unicode=True, sort_keys=False, width=100))
CLAIM_FIELDS_DROP = {'action','tags_removable_in','still_pending','tags_remain_on','verified_part','computed_date'}

def claim_by_id(cl, i):
    for c in cl:
        if c['id'] == i: return c
    return None

def apply_claim(cl, e, log, src):
    a, i = e.get('action'), e.get('id')
    body = {k: v for k, v in e.items() if k not in ('action',)}
    if a is None and 'claim_fa' in e: a = 'add'           # claims_add بدون action
    if a == 'add':
        if claim_by_id(cl, i): claim_by_id(cl, i).update(body)
        else: cl.append(body)
    elif a in ('replace', 'partial_upgrade', 'downgrade'):
        c = claim_by_id(cl, i)
        if c is None: log.append(f'{src}: {a} روی claim ناموجود {i} → افزوده شد'); cl.append(body); return
        c.update(body)
        if a == 'partial_upgrade': c['verification_note'] = e.get('still_pending')
    elif a == 'keep':
        c = claim_by_id(cl, i)
        if c is not None:
            for k in ('note', 'blocking', 'verification'):
                if k in e: c[k] = e[k]
    elif a == 'supersede':
        c = claim_by_id(cl, i)
        if c is not None: c['verification'] = 'disputed' if False else c.get('verification'); c['superseded_by'] = e.get('replaced_by'); c['status'] = 'superseded'
    elif a == 'withdraw':
        c = claim_by_id(cl, i)
        if c is not None: c['status'] = 'withdrawn'; c['withdrawn_reason'] = e.get('reason'); c['superseded_by'] = e.get('replaced_by')
    elif a == 'dedupe':
        seen = False
        for c in list(cl):
            if c['id'] == i:
                if seen: cl.remove(c)
                seen = True
    elif a == 'tag_in_chapters':
        c = claim_by_id(cl, i)
        if c is not None: c['tagged_in_chapters'] = e.get('chapters'); c['tag_applied'] = e.get('tag_applied')
    else:
        log.append(f'{src}: action ناشناخته {a} ({i})')

GOVINFO = 'https://www.govinfo.gov/app/details/PLAW-119publ60'
USC = 'https://uscode.house.gov/us/usc/t50/s4581/'
def corrections(cl):
    """اصلاحات پس از ادغام (ناسازگاری‌های بین دورها). منابع فقط URLهایی‌اند که خودِ وصله‌ها آورده‌اند."""
    g = lambda i: claim_by_id(cl, i)
    c = g('CLM-IRAN-DELTA')  # ERR-14: §560.210 → §560.207؛ EO 13871 از استدلال حذف (ERR-15 / CLM-IRAN-EO13871)
    c['claim_fa'] = c['claim_fa'].replace('§ 560.210','§ 560.207').replace('E.O. 13871، ','')
    c['pin_cite'] = '31 C.F.R. § 560.207; Exec. Order Nos. 13,846, 13,902, 13,599; COINS Act definition of country of concern'
    c['source_url'] = 'https://www.ecfr.gov/current/title-31/part-560/section-560.207'; c.pop('source_urls', None)
    c = g('CLM-COINS-SUNSET'); c.pop('note', None); c.pop('verify_action', None); c['source_url'] = GOVINFO
    g('CLM-COINS-SUBTITLE-D')['source_url'] = GOVINFO
    for i in ('CLM-COINS-LIST-DISCRETION','CLM-COINS-PROCEDURAL-SAFEGUARDS','CLM-COINS-GREENFIELD-STATUTORY','CLM-COINS-LP-AGGREGATION'):
        g(i)['source_url'] = USC
    # --- R10: تأیید با منابع اولیه (۲۰۲۶-۱۱-۲۹) ---
    V = dict(tier='T1', verification='verified', verified_on='2026-11-29', blocking=False)
    c = g('CLM-CN-ORDER834'); [c.pop(k, None) for k in ('note','verify_action','tag_applied')]
    c.update(V, confidence='high', source_url='https://www.gov.cn/zhengce/content/202604/content_7064837.htm',
             pin_cite='国令第834号, arts. 7, 9, 10, 14-16, 18 (signed Mar. 31, 2026; in force on promulgation; published Apr. 7, 2026)')
    c = g('CLM-CN-ORDER835'); [c.pop(k, None) for k in ('note','verify_action','tag_applied')]
    c.update(V, confidence='high', claim_fa='فرمان ۸۳۵ (امضا ۲۰۲۶-۰۴-۰۷، انتشار و اجرا ۲۰۲۶-۰۴-۱۳؛ ۲۰ ماده): شناسایی به‌دست «国务院法治部门» (وزارت دادگستری)، فهرست موجودیت‌های خبیث، دستور منع اجرا، دعوای مدنی.',
             source_url='https://www.gov.cn/zhengce/content/202604/content_7065398.htm',
             pin_cite='国令第835号, arts. 6, 8, 13, 14, 17')
    if not g('CLM-CN-ORDER835-SCOPE'):
        cl.append(dict(id='CLM-CN-ORDER835-SCOPE', claim_fa='فرمان ۸۳۵ مستقیماً فقط بر سرزمین اصلی اعمال می‌شود، نه هنگ‌کنگ و ماکائو.', tier='T4', confidence='low',
                       verification='pending', blocking=False, chapters=[8], verify_action='متن فرمان ساکت است؛ نیازمند تحلیل Basic Law Annex III یا منبع معتبر'))
    c = g('CLM-EAR-AFFILIATES'); c.pop('note', None); c.pop('verify_action', None)
    c.update(V, tier='T1', confidence='high',
             claim_fa='قاعدهٔ وابسته‌ها: IFR مؤثر ۲۰۲۵-۰۹-۲۹ (انتشار FR ۲۰۲۵-۰۹-۳۰)؛ تعلیق یک‌ساله ۲۰۲۵-۱۱-۱۰ تا ۲۰۲۶-۱۱-۰۹؛ تمدید تا ۲۰۲۷-۰۱-۱۰ با قاعدهٔ نهایی منتشرشده در ۲۰۲۶-۱۱-۰۹. معلق نه نسخ.',
             pin_cite='FR Doc. 2025-19846 (90 Fed. Reg. 50,857); FR Doc. 2026-22793 (Nov. 9, 2026)',
             source_urls=['https://www.govinfo.gov/content/pkg/FR-2025-11-12/html/2025-19846.htm','https://public-inspection.federalregister.gov/2026-22793.pdf'],
             verification_note='شمارهٔ صفحهٔ 91 Fed. Reg. 70,789 فقط از منبع ثانویه (NatLawReview) آمده؛ در متن نیاید.')
    c = g('CLM-CFIUS-STATS'); c.pop('note', None); c.pop('verify_action', None)
    c.update(V, confidence='high', claim_fa='گزارش سالانهٔ CFIUS برای ۲۰۲۵ (۲۰۲۶-۰۸-۰۷): ۳۴۷ اعلان و اظهارنامه؛ ۶۷٪ معاملات متمایز در ارزیابی ۳۰‌روزه یا بررسی اولیهٔ ۴۵‌روزه ترخیص شد.',
             source_url='https://home.treasury.gov/news/press-releases/sb0599', pin_cite='Treasury Press Release (Aug. 7, 2026); CY2025 CFIUS Annual Report')
    if not g('CLM-CFIUS-STATS-DETAIL'):
        cl.append(dict(id='CLM-CFIUS-STATS-DETAIL', claim_fa='تفکیک ۲۰۷ اعلان/۱۴۰ اظهارنامه، ۱۵ مورد تسکین، و سهم پرونده‌های چینی در ۲۰۲۵.', tier='T3', confidence='medium', verification='pending',
                       blocking=False, chapters=[3, 11], verify_action='fetch https://www.cfius.gov/files/2025-cfius-annual-report.pdf (Tables I-1…); تا آن زمان عددی در متن نیاید'))
    c = g('CLM-CN-ORDER37-ART22-GAP')
    c.update(verification='pending', note='متن ماده ۲۲ تأیید شد (ارجاع به مقررات CSRC با هماهنگی دفتر سازوکار). جست‌وجوی ۲۰۲۶-۱۱-۲۹ مقررهٔ اجرایی نیافت؛ این نبودِ شواهد است، نه اثبات نبود.',
             source_url='https://com.gd.gov.cn/attachment/0/510/510766/4072838.pdf')
    c = g('CLM-IRAN-EO13871'); c.update(V, confidence='high', claim_fa='E.O. 13871 (۸ مه ۲۰۱۹؛ بخش آهن، فولاد، آلومینیوم و مس) در 31 C.F.R. Part 562 اجرا می‌شود، نه مبنای ITSR (Part 560)؛ ابزار آن تحریم معاملات مهم در این بخش‌هاست.',
             source_url='https://www.govinfo.gov/content/pkg/FR-2019-08-07/html/2019-16842.htm', pin_cite='84 Fed. Reg. 20,761 (May 10, 2019); 84 Fed. Reg. 38,545 (Aug. 7, 2019)'); c.pop('verify_action', None)
    g('CLM-IRAN-EO-CITES')['chapters'] = [1, 12]; g('CLM-IRAN-EO-CITES').pop('verify_action', None)
    c = g('CLM-IRAN-EO13871'); c['chapters'] = [12]; c['verify_action'] = c.pop('note')

def main():
    log = []
    claims, thr, ev, reg = (ld(DATA/'base'/f) for f in ('claims.yaml','thresholds.yaml','events.yaml','regimes.yaml'))
    errata = claims.get('errata') or []
    cl = claims['claims']; T = thr['thresholds']; E = ev['events']
    adj = reg.setdefault('adjacent_regimes', [])
    for name in ORDER:
        p = ld(PATCH/f'{name}.yaml')
        for k in ('claims_update','claims_add','claims_fix','claims_final_update'):
            for e in p.get(k, []) or []: apply_claim(cl, e, log, name)
        for e in p.get('errata_add', []) or []:
            errata = [x for x in errata if x.get('id') != e['id']] + [e]
        for e in p.get('thresholds_add', []) or []:
            T[:] = [x for x in T if x['id'] != e['id']] + [e]
        for e in p.get('thresholds_replace', []) or []:
            old = next((x for x in T if x['id'] == e['id']), None)
            if old: old.update(e)
            else: T.append(e)
        for e in p.get('events_add', []) or []:
            if not any(x.get('date')==e.get('date') and x.get('event_fa')==e.get('event_fa') for x in E): E.append(e)
        for e in p.get('events_fix', []) or []:
            if isinstance(e, dict) and 'date' in e: E.append(dict(e))
        for e in p.get('adjacent_regimes_add', []) or []:
            adj[:] = [x for x in adj if x['id'] != e['id']] + [e]
        for e in p.get('regimes_update', []) or []:
            r = next((x for x in reg['regimes'] if x['id'] == e['id']), None)
            if r: r.update({k: v for k, v in e.items() if k not in ('action', 'id')})
            else: log.append(f'{name}: regime {e["id"]} یافت نشد')
        if 'schema_change' in p:
            sc = p['schema_change']
            for r in reg['regimes'] + adj: r.setdefault(sc['add_field'], 'active')
    corrections(cl)
    # پاک‌سازی claimهای supersede/withdraw از gate (برچسب می‌ماند؛ validate باید نادیده بگیرد)
    ev['events'] = sorted(E, key=lambda x: str(x.get('date')))
    claims['errata'] = errata
    claims['patches_applied'] = ORDER
    dump(claims, DATA/'claims.yaml'); dump(thr, DATA/'thresholds.yaml'); dump(ev, DATA/'events.yaml'); dump(reg, DATA/'regimes.yaml')
    dump({'errata': errata}, DATA/'errata.yaml')
    print(f'claims={len(cl)} thresholds={len(T)} events={len(ev["events"])} errata={len(errata)} adjacent={len(adj)}')
    for l in log: print(' note:', l)

if __name__ == '__main__': main()
