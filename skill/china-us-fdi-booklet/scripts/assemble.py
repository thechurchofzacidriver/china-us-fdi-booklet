#!/usr/bin/env python3
"""P5: per-chapter Bluebook endnotes + combined MD + RTL PDF.
Usage: python assemble.py --chapters chapters/ --out build/ [--engine weasyprint|xelatex]
Each chapters/cN.md uses inline [^cN-k] and definitions [^cN-k]: <span class="bb">...</span>
"""
import argparse, pathlib, re, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent

def localize_footnotes(md, n):
    """Convert [^cN-k] refs+defs into superscript + per-chapter numbered endnotes."""
    defs = dict(re.findall(r'^\[\^(c%d-\d+)\]:\s*(.+)$' % n, md, re.M))
    order = []
    def repl(m):
        key = m.group(1)
        if key not in order:
            order.append(key)
        return f"<sup>{order.index(key)+1}</sup>"
    # definition lines must be removed BEFORE refs are rewritten, otherwise they
    # turn into "<sup>k</sup>: ..." and stay inside the body text
    body = re.sub(r'^\[\^c%d-\d+\]:.*$\n?' % n, '', md, flags=re.M)
    body = re.sub(r'\[\^(c%d-\d+)\]' % n, repl, body)
    order += [k for k in defs if k not in order]
    body = re.sub(r'^## منابع و پانوشت‌های فصل.*$', '', body, flags=re.M)
    if order:
        notes = "\n\n## منابع و پانوشت‌های فصل\n\n<div class=\"endnotes\">\n\n"
        notes += "\n".join(f"{i+1}. {defs.get(k,'[نیازمند تأیید]')}" for i, k in enumerate(order))
        notes += "\n\n</div>\n"
        body = body.rstrip() + notes
    return body

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--chapters", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--engine", default="weasyprint", choices=["weasyprint", "xelatex"])
    a = ap.parse_args()
    cdir, out = pathlib.Path(a.chapters), pathlib.Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    fm = (ROOT / "assets/templates/front-matter.md").read_text(encoding="utf-8")
    import yaml
    snap = yaml.safe_load((ROOT / "data/claims.yaml").read_text(encoding="utf-8"))["snapshot_date"]
    fm = fm.replace("{{snapshot_date}}", snap)
    parts = [fm]
    for f in sorted(cdir.glob("c*.md"), key=lambda p: int(re.search(r'c(\d+)', p.stem).group(1))):
        n = int(re.search(r'c(\d+)', f.stem).group(1))
        parts.append(f"\n\n<div class=\"chapter\">\n\n{localize_footnotes(f.read_text(encoding='utf-8'), n)}\n\n</div>")
    combined = "\n".join(parts)
    md_path = out / "booklet.md"
    md_path.write_text(combined, encoding="utf-8")
    html_path = out / "booklet.html"
    css = ROOT / "assets/styles/rtl.css"
    subprocess.run(["pandoc", str(md_path), "-f", "markdown", "-t", "html5", "-s",
                    "--metadata", "lang=fa", "--css", str(css), "-o", str(html_path)], check=True)
    pdf_path = out / "booklet.pdf"
    if a.engine == "weasyprint":
        subprocess.run(["weasyprint", str(html_path), str(pdf_path)], check=True)
    else:
        subprocess.run(["pandoc", str(md_path), "-o", str(pdf_path), "--pdf-engine=xelatex",
                        "-V", "lang=fa", "-V", "mainfont=Vazirmatn"], check=True)
    print("✓ MD:", md_path, "\n✓ PDF:", pdf_path)

if __name__ == "__main__":
    main()
