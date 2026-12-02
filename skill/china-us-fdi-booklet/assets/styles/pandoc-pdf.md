# رندر PDF فارسی (RTL)

مسیر پیشنهادی (RTL پایدار): MD → HTML (pandoc) → PDF (weasyprint).
weasyprint نسبت به xelatex/bidi برای فارسی روان‌تر است.

دستور (در scripts/assemble.py خودکار می‌شود):
  pandoc combined.md -f markdown -t html5 -s --metadata lang=fa \
    --css assets/styles/rtl.css -o combined.html
  weasyprint combined.html booklet.pdf

پیش‌نیازها: pandoc، weasyprint، فونت Vazirmatn (یا Noto Naskh Arabic).
نصب فونت: فایل Vazirmatn را در سیستم نصب کن یا @font-face در rtl.css اضافه کن.

مسیر جایگزین (اگر weasyprint نبود): pandoc → xelatex با polyglossia/bidi:
  pandoc combined.md -o booklet.pdf --pdf-engine=xelatex \
    -V lang=fa -V mainfont="Vazirmatn" -H assets/styles/header.tex
header.tex باید \usepackage{bidi} و \setmainfont{Vazirmatn} داشته باشد.
توجه: پانوشت‌های پایان فصل در مسیر xelatex باید به‌صورت بخش دستی باشند (assemble.py
این کار را می‌کند)، نه پانوشت سراسری pandoc.
