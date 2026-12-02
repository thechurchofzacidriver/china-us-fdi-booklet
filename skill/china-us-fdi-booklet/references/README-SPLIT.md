# راهنمای split در KIMI
- جداکنندهٔ هر ماژول: خطی که با «■ FILE: » شروع می‌شود (بین دو خط ═).
- مسیر بعد از «FILE: » همان مسیر نسبی فایل در اسکیل است.
- محتوای هر ماژول داخل یک بلوک ``` است؛ بلوک را باز کن و محتوای خام را در مسیر بنویس.
- ترتیب پیشنهادی ساخت: SKILL.md → data/ → references/ → assets/ → scripts/ → evals/.
- پس از split: `pip install pyyaml weasyprint` و نصب pandoc + فونت Vazirmatn.
- اولین اجرا: `python scripts/validate_facts.py` — باید به‌خاطر لنگرهای pending خطا بدهد.
  این درست است؛ یعنی P0 (دسترسی وب) باید اول اجرا شود.
- پس از P0 و verified شدن claims: validate باید سبز شود → آنگاه تولید کتاب‌چه.
