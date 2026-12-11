# راهنمای مشارکت

این کتابچه تحلیل سیاستی عمومی است، نه مشاورهٔ حقوقی. هر گزارهٔ حقوقی به یک ادعا در دفتر ادعاها وصل است؛ برای همین، کمک اصلی، نشان دادن ادعایی است که با متن قانون یا منبع نمی‌خواند.

## راه‌های کمک
- **خطای منبع یا عدد:** فرم «خطای منبع یا عدد» در Issues.
- **نقد تخصصی ادعا:** فرم «نقد تخصصی ادعا».
- **پرسش حقوقی:** فرم «پرسش حقوقی».

## ادعاها کجا ثبت می‌شوند
پوشهٔ `skill/china-us-fdi-booklet/data/`:
- `claims.yaml`: هر ادعا شناسه (مثل `CLM-CFIUS-FIRRMA`)، متن فارسی (`claim_fa`)، رده (`tier`: `T1`/`T2`)، وضعیت راستی‌آزمایی (`verification`)، تاریخ (`verified_on`)، ارجاع دقیق (`pin_cite`)، `source_url` و فصل‌های مرتبط دارد.
- وضعیت‌ها (طبق `scripts/validate_facts.py`): `verified`، `pending`، `disputed`، `confirmed-gap` (فقدان مستند، با ردیف جست‌وجو) و `conflict`.
- `errata.yaml`: خطاهای اصلاح‌شده با «بود/شد» و ادعای اصلاح‌کننده.
- `search-log.yaml`: جست‌وجوهای بی‌نتیجه.
- تاریخ برش داده‌ها در سرِ `claims.yaml` (`snapshot_date`) آمده است.

## فرایند Pull Request
1. اول Issue باز کنید و شناسهٔ ادعا را بنویسید.
2. در PR، ادعا را در `claims.yaml` و متن فصل را در `chapters/` با هم اصلاح کنید؛ اگر خطای ماهوی بود، ردیف `errata.yaml` هم اضافه کنید.
3. `python skill/china-us-fdi-booklet/scripts/validate_facts.py` را اجرا کنید و نتیجه را در PR بگذارید.
4. شرح تغییر را در `skill/china-us-fdi-booklet/CHANGELOG.md` بنویسید.

## مجوز
با ارسال مشارکت می‌پذیرید که کار با CC BY-NC 4.0 منتشر شود (`LICENSE`). اجزای ثالث: `THIRD_PARTY.md`.
