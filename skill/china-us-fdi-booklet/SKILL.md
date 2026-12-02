---
name: china-us-fdi-booklet
description: >
  Produces a dated, citable, publication-grade PERSIAN booklet comparing the
  China–US bilateral FDI national-security regimes, aimed at POLICYMAKERS.
  Use when the user asks for a report/booklet/comparative or policy analysis of
  CFIUS (US inbound), OISP/COINS (US outbound), Order 837 + NDRC (China outbound),
  FIL/security review (China inbound), or the strategic/policy/third-country
  dimensions of China–US capital flows. Also use for short Q&A on these regimes.
  حتماً از این اسکیل استفاده کن هر وقت کاربر دربارهٔ CFIUS، کمیتهٔ سرمایه‌گذاری خارجی، COINS، OISP،
  فرمان ۸۳۷ و ۸۳۴ و ۸۳۵ چین، NDRC، قانون سرمایه‌گذاری خارجی چین (FIL)، بررسی امنیتی سرمایه‌گذاری،
  سرمایه‌گذاری خروجی/ورودی چین و آمریکا، یا «کتابچه/گزارش/تحلیل سیاستی روابط سرمایه‌ای چین و آمریکا»،
  فصل‌های همین کتابچه، پانوشت و ارجاع، راستی‌آزمایی یا به‌روزرسانی داده، یا زاویهٔ ایران/کشور ثالث پرسید،
  حتی اگر نام اسکیل را نیاورد.
---

# China–US FDI Regulations — Booklet Factory (v2.3 non-prescriptive + narrative layer, patches R2–R9 merged + R15 gates)

OUTPUT LANGUAGE: Persian (fa). AUDIENCE: policymakers (not deal counsel).
FORMATS: Markdown + PDF (RTL). CITATIONS: Bluebook style, rendered as ENDNOTES
at the end of EACH chapter. SNAPSHOT DATE: read from data/claims.yaml.

## 0. The one rule that matters most
Never re-type a number, date, threshold, penalty, or sector list from memory.
Read it from data/*.yaml. Tables are rendered by scripts/build_matrix.py, not by
the model. If a fact is missing, run P0 (web fetch) or mark [نیازمند تأیید].

## 1. Hard rules (non-negotiable)
1. THREE-STATE LABEL on every regime, everywhere:
   🟢 in_force | 🟡 adopted_pending (enacted, not yet effective) | 🔴 proposed.
   Never present a 🔴 proposed rule as binding. (e.g. biotech/superintelligence/
   hypersonics/HPC expansion is 🔴 until the final rule, expected ~March 2027.)
2. Every legal proposition carries a citation ID resolving to data/claims.yaml /
   references/09-sources. No ID → tag [نیازمند تأیید] and EXCLUDE from the
   executive summary.
3. Separate three layers explicitly: قانون مکتوب / رویهٔ اجرایی / استنباط نویسنده.
4. No fabricated case names, statistics, docket numbers, order numbers, or URLs.
   Statistics only from the data layer, with source + year.
5. Distinguish self-executing statutory provisions from those needing implementing
   regulations (critical for COINS).
6. LANGUAGE STANDARD (plain Persian for the general reader):
   a. Body text NEVER contains bare Chinese/English words glued into Persian sentences.
      Use the Persian equivalent from references/09-glossary-fa-en.md; the original goes in
      parentheses ONLY at first use per chapter (e.g. «تأییدیهٔ پیشینی (核准)» vs «ثبت (备案)» —
      this distinction drives chapter 5). Chinese is allowed bare only in law titles 《…》,
      endnotes, the glossary and chapter 14's source list.
   b. Short sentences, one idea each; explain each acronym once (CFIUS, OISP, NDRC…); no
      untranslated jargon (say «سرمایه‌گذاری تازه‌تأسیس (greenfield)», «رصد تا مالک نهایی»).
   c. Full register rules live in references/10-style-register-fa.md (core, MANDATORY load),
      10b (templates, load when writing) and 10c (this domain's extension). Chapter→register map: c1=L1, c2/c7–c11/c13/c14=L2, c3–c6/c12/c15=L3.
   d. P5 gate: `python scripts/lint_register.py chapters` must show 0 🔴; 🟡 are logged in the editor note.
7. Disclaimer: general policy analysis, NOT legal advice for a specific deal.
8. STALENESS GATE: if today > snapshot_date + 30 days, warn and require P0 refresh before generating.
   Run `python scripts/validate_facts.py` first (exit 1 on a stale snapshot); only then build outputs:
   `assemble.py` → combined MD + RTL PDF, `build_html.py` → multi-view web book (template `assets/templates/book-shell.html`).
9. Pending-verification claims (verification: pending) may appear ONLY with an
   explicit [نیازمند تأیید] tag and never as settled fact in ch.1.
10. CLAIM LINKS: after a sentence that rests on a data-layer claim write `<!--clm:CLM-ID-->` (several: `<!--clm:A,B-->`).
   `scripts/claim_links.py` fails on unknown/superseded/withdrawn ids, on a pending/disputed claim without a
   [نیازمند تأیید] tag in the same paragraph, and on ANY pending claim in c1. It also prints coverage (linked/active claims):
   link new and edited sentences as you touch them; the backlog is old text, not a failure. When a claim's `tags_removable_in`
   lists a chapter, remove the stale tag there and link the sentence (R15 did this for c1 §8).
11. VERIFICATION STATES: `pending` | `verified` | `disputed` | `confirmed-gap` | `conflict`. `confirmed-gap` (documented absence) requires a
   row in data/search-log.yaml for that claim (`scripts/log_search.py`); `conflict` requires `conflict_id` in data/conflicts.yaml.
   Source disagreements are recorded, never silently resolved. Absence without a logged search is NOT a gap — it stays pending.

## 1b. Hard rules added in v2.3 (thesis and narrative)
12. NON-PRESCRIPTIVE (تجویزناپذیری): هیچ ویژگی‌ای از رژیم آمریکا یا چین به‌عنوان «درس»، «الگوی قابل‌تقلید» یا توصیهٔ طراحی برای کشور سوم (یا برای طرف مقابل) نیاید. جملهٔ دستوری («آستانه را … بسنج»، «جریمه را … تنظیم کن»، «باید … شود») دربارهٔ طراحی رژیم ممنوع است. هر گزارهٔ «انتقال» شرطی و وابسته به ساختار نوشته شود: «این ویژگی به <ساختار مالی/اداری/سیاسی> وابسته است؛ در نبود آن، <نتیجه>». در هر فصل تطبیقی (c7، c11، c14) آزمون معیار-مقابل هست: هر مدل یک‌بار با معیار مدل دیگر سنجیده می‌شود (آمریکا با پیش‌بینی‌پذیری و کنترل ارز؛ چین با شفافیت و قابلیت اعتراض). فرضیه یک عدسی است، نه اثبات؛ c13 باید آزمون‌هایی بنامد که اگر برآورده نشوند فرضیه ضعیف می‌شود. c11 §11.5.1 و c12 «سه درس» با این قاعده بازنویسی شوند.
13. NARRATIVE FROM DOCUMENTED FACTS ONLY (روایت فقط از واقعیت مستند): روایت از رویدادهای ثبت‌شده ساخته می‌شود، نه صحنه‌سازی. هر «پروندهٔ واقعی» تاریخ، شناسهٔ پانوشت و پیوند claim دارد (`<!--clm:…-->`). ممنوع: گفت‌وگو و افکار ساختگی، شخصیت یا نام ساختگی، عدد بی‌منبع، گشودن شکاف داده با حدس. تنها جای سناریوی فرضی c10 است و با برچسب «فرضی» می‌آید. برچسب‌های ۳‌حالتهٔ 🟢🟡🔴 و سه لایهٔ قانون/رویه/استنباط داخل روایت هم حفظ شوند و «استنباط ما:» همچنان جدا بماند.

## 2. Routing (progressive disclosure)
Load ONLY what the task needs. SKILL.md is a router, not the knowledge base.
- Short Q&A → load the single relevant references/0X file + the fact pack.
- Full booklet → follow §3 passes; per chapter load only its reference + fact pack
  + chapter brief (from assets/booklet-outline.yaml) + prior-chapter summary.
- Never load all references at once. Each reference ≤ ~2,500 words.
- Fact pack (~1,500 tokens) is generated by scripts/build_matrix.py --fact-pack.

## 3. Generation pipeline (passes)
P0 VERIFY (web access REQUIRED): fetch primary sources for every claim with
   verification: pending in data/claims.yaml. Update confidence + verified_on +
   source URL + pin-cite. Freeze snapshot. → USER CHECKPOINT.
P1 STRUCTURE: build fact pack + confirm outline (assets/booklet-outline.yaml).
   → USER CHECKPOINT.
P2 TABLES/FIGURES: run build_matrix.py (comparison matrix, four-gates, timelines,
   decision trees). Deterministic; model does not hand-write numbers.
P3 DRAFT: write chapters one pass each, per outline word budget + required
   elements. Chapter 7 (comparative) is the pilot → USER CHECKPOINT.
P4 CROSS-REVIEW: reconcile contradictions, numeric consistency vs data layer,
   tone, three-state labels. Run lint_report.py.
P5 GATE + ASSEMBLE: `python scripts/final_gate.py` must print PASS (validate_facts · lint_register · lint_lang ·
   claim_links · check_endnotes · lint_report · c1 tag-free; `--strict-tags` also forbids any open tag). Then assemble.py →
   combined MD + RTL PDF (per-chapter Bluebook endnotes). → USER DELIVERY. Report to the user: gate result, open
   [نیازمند تأیید] items by chapter, claim-link coverage, and ≤2 decisions needed.

## 4. Citation convention (Bluebook + per-chapter endnotes)
- Inline marker: [^cN-k] where N=chapter, k=序号.
- Each chapter ends with: ## منابع و پانوشت‌های فصل
- Each endnote is a Bluebook-formatted citation wrapped for LTR embedding:
  <span class="bb">...Bluebook...</span>
- assemble.py localizes footnotes per chapter (converts to superscript + numbered
  endnote list at that chapter's end). Do NOT rely on global pandoc footnotes.
- Source tiers: T1 statute/reg text · T2 official guidance · T3 top firm alerts /
  wire services · T4 secondary. NO legal proposition rests solely on T3/T4.

## 5. Audience calibration (policymakers)
Weight: comparative framework + asymmetries + stacking + strategic/policy
implications + third-country/Iran angle + outlook. Deal mechanics appear only to
illustrate HOW the regimes bite (ch.10), not as a counsel toolkit. Register:
analytical, formal Persian; English legal terms in parentheses on first use.

## 6. Files
references/00-snapshot.md … 09-glossary-fa-en.md  (stable knowledge, Persian)
data/regimes|thresholds|timelines|events|claims.yaml  (volatile facts, SoT)
assets/booklet-outline.yaml, templates/, styles/, figures/
scripts/validate_facts|build_matrix|assemble|lint_report|diff_snapshot(_v2)|apply_patches.py
scripts/final_gate|claim_links|check_endnotes|lint_lang|log_search|selftest.py  (R15; `python scripts/selftest.py` = tool health, tests/clean + tests/defects)
data/conflicts.yaml, data/search-log.yaml  (R15 registers)
data/base/ (pre-patch originals), data/patches/ (R2–R9 audit trail), data/errata.yaml (ERR-01…21)
chapters/c0…c15 (c0=مقدمه و ایدهٔ ناظر، c14=جمع‌بندی، c15=پیوست), chapters/patches/ (audit trail)
references/10*-style-*.md, scripts/lint_register.py
evals/rubric.md, evals/cases.md
CHANGELOG.md  ← read first when asked "what changed / what is still open"

## 6b. Narrative layer L2-N (v2.3، سطح «متوسط»)
هدف: خواندنی و کاشفانه، بدون دست‌زدن به دقت. لایهٔ L2-N روی فصل‌های c3–c13 اعمال می‌شود؛ c1 (L1) بی‌روایت و BLUF می‌ماند؛ c15 بی‌روایت است؛ c0 و c14 قلاب و «بازگشت به معما» دارند.
- **قلاب (≤۱۲۰ کلمه):** بعد از بلوک «پرسش ناظر»؛ یک رویداد واقعی یا معما («چرا دو کشور با یک هدف، دو قفل متفاوت ساختند؟»)؛ پاسخ را همان‌جا کامل نمی‌دهد ولی بیش از یک پاراگراف معلق نمی‌ماند.
- **«پروندهٔ واقعی: …» (۱ تا ۳ در هر فصل؛ ۱۵۰ تا ۲۵۰ کلمه؛ در L3 حداکثر یکی):** ساختار ثابت: چه شد (تاریخ، منبع) ← قاعده چه کرد ← این پرونده دربارهٔ ساختار آن مدل چه نشان می‌دهد (با «استنباط ما:»). نمونه‌های مجاز از لایهٔ داده: فرمان‌های ۸۳۴/۸۳۵ در برابر تعلیق قاعدهٔ وابسته‌ها؛ جریمهٔ «عدم اعلام»؛ غروب هفت‌سالهٔ COINS.
- **پل:** پایان هر فصل یک جملهٔ کنجکاوی‌ساز که به فصل بعد وصل است (جایگزین پل خنثی).
- **بدنه:** رابط‌های علّی، فعل به‌جای اسم‌مصدر، پرسش‌های «چرا» به‌جای فهرست؛ آستانهٔ جمله و پاراگراف `lint_register` بدون تغییر. صفت ارزشی، «شگفت‌انگیز»، و تعلیق مصنوعی ممنوع (نشانهٔ ترویجی).
- **گیت‌های روایی (انسانی، پیش از P5):** N1 هر پرونده تاریخ + پانوشت + clm دارد؛ N2 چیزی ساخته‌شده نیست؛ N3 جملهٔ دستوری طراحی نیست (قاعدهٔ ۱۲)؛ N4 در c7 و c14 آزمون معیار-مقابل هست.
- **ابزار (R16، انجام‌شد):** `references/10c-style-domain-ext.md` شامل L2-N است و `scripts/lint_register.py` گیت‌های N0، N1، N3، N4 را خودکار می‌گیرد. نشانگرهای نامرئی: `<!--n:hook-->`، `<!--n:bridge-->`، `<!--n:case-->`، `<!--n:counter-->`. تا `STRICT_N = False` است این گیت‌ها 🟡‌اند؛ پس از بازنویسی c7، c11، c12 و c14 آن را True کن.
- **پایلوت:** c7 (پایلوت سنتی اسکیل) اول با L2-N و قاعدهٔ ۱۲ بازنویسی می‌شود، سپس چک‌پوینت کاربر، سپس تعمیم.

## 7. Known open items (do not present as settled)
Verified 2026-11-29 from primary sources: Orders 834/835 (gov.cn), EAR Affiliates rule (FR Doc. 2025-19846, 2026-22793),
CFIUS CY2025 headline stats (Treasury press release), E.O. 13871 (Part 562). Still pending (none blocking):
CLM-CN-ORDER37-ART22-GAP (CSRC implementing measures — no evidence found), CLM-CN-ORDER835-SCOPE (HK/Macau scope: text silent),
CLM-CFIUS-STATS-DETAIL (needs the CY2025 report PDF itself).

## 8. ایدهٔ ناظر (جاری در کل کتاب)
هر کشور سرمایهٔ خارجی را چنان ضابطه‌مند می‌کند که به سود خودش باشد. هر فصل: (الف) بلوک «پرسش ناظر این فصل + پیوند با فصل قبل» بعد از H1؛ (ب) بخش پایانی «جمع‌بندی: پاسخ به ایدهٔ ناظر» با پاسخ و «پل» به فصل بعد. سه پرسش ناظر: چه چیزی حفظ می‌شود؟ هزینه را چه کسی می‌پردازد؟ چرا با ساختار همان کشور جور است؟ فصل‌های جدید باید این دو قاب را داشته باشند (در c1 بدون ارجاع به شمارهٔ فصل).