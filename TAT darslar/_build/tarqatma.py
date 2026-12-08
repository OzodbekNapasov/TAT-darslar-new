# -*- coding: utf-8 -*-
"""Tarqatma PDF: A4 tik, ikki yarim (yuqorida 1-, pastda 2-variant), o'rtasidan qirqiladi.
Excel darslaridagi (yasash.py) usul: HTML -> Edge --print-to-pdf, matn avtomatik sig'diriladi."""
import html
import shutil
import subprocess
import tempfile
from pathlib import Path

EDGE = next((p for p in [r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
                         r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
                         r"C:\Program Files\Google\Chrome\Application\chrome.exe"] if Path(p).exists()), None)

CSS = """
@page { size: A4; margin: 0; }
:root { --s: 1; }
* { box-sizing: border-box; }
body { margin: 0; font-family: "Times New Roman", Times, serif; color: #000; }
.page { width: 210mm; height: 297mm; page-break-after: always; position: relative; }
.page:last-child { page-break-after: auto; }
.half { height: 148.5mm; padding: 7mm 10mm 3mm; overflow: hidden; }
.cut { position: absolute; left: 0; right: 0; top: 148.5mm; border-top: 1px dashed #000; }
.cut span { position: absolute; left: 4mm; top: -2.6mm; background: #fff; font-size: calc(9pt * var(--s)); padding: 0 1mm; }
.top { display: flex; justify-content: space-between; align-items: baseline; font-size: calc(13pt * var(--s)); }
.top b { font-size: calc(14pt * var(--s)); }
.var { border: 1.5px solid #000; padding: 0 8px; font-weight: bold; font-size: calc(14pt * var(--s)); }
.who { font-size: calc(12pt * var(--s)); margin: 2mm 0 2.5mm; }
.intro { font-size: calc(12pt * var(--s)); font-style: italic; margin: 0 0 1.5mm; }
.task { font-size: calc(12.5pt * var(--s)); margin: 0; padding: 0; list-style: none; }
.task li { display: flex; gap: 2.2mm; margin-bottom: 1.4mm; line-height: 1.28; }
.task li::before { content: ""; flex: 0 0 3.6mm; height: 3.6mm; margin-top: 0.9mm; border: 1.2px solid #000; }
.ans { font-size: calc(12.5pt * var(--s)); margin: 2mm 0 0; line-height: 1.9; }
.ans u { display: inline-block; min-width: 38mm; border-bottom: 1px solid #000; text-decoration: none; }
.mark { font-size: calc(11pt * var(--s)); margin-top: 1.5mm; }
table.dt { border-collapse: collapse; margin: 0 0 1.8mm; font-size: calc(12pt * var(--s)); }
table.dt td, table.dt th { border: 1px solid #000; padding: 0.4mm 2.2mm; text-align: left; }
table.dt th { background: #eee; }
table.dt td.n { text-align: right; }
"""

FIT_JS = """<script>
(function () {
  var halves = [].slice.call(document.querySelectorAll('.half'));
  function ok() { return halves.every(function (h) { return h.scrollHeight <= h.clientHeight + 1; }); }
  var lo = 0.55, hi = 1.3;
  for (var i = 0; i < 14; i++) { var m = (lo + hi) / 2; document.documentElement.style.setProperty('--s', m); if (ok()) lo = m; else hi = m; }
  document.documentElement.style.setProperty('--s', lo);
})();
</script>"""


def card(dars, mavzu, k, v):
    tasks = "".join("<li><span>%s</span></li>" % t for t in v["tasks"])
    ans = "".join("<div>%s <u></u></div>" % html.escape(a) for a in v.get("answers", []))
    return ('<div class="half"><div class="top"><span><b>%s-dars.</b> %s</span><span class="var">%d-variant</span></div>'
            '<div class="who">F.I.Sh.: ____________________________ &nbsp; Guruh: ______ &nbsp; Sana: ________</div>'
            '<p class="intro">%s</p>%s<ul class="task">%s</ul><div class="ans">%s</div>'
            '<div class="mark">Baho (3 / 4 / 5): ______ &nbsp; O\u2018qituvchi imzosi: ____________</div></div>'
            % (dars, html.escape(mavzu), k, v["intro"], v.get("extra", ""), tasks, ans))


PLAIN_CSS = """
.pmavzu { font-size: calc(13pt * var(--s)); margin: 0 0 2mm; }
.half table.dt { width: 100%; }
.half table.dt td.e { min-width: 30mm; }
.note { font-size: calc(11.5pt * var(--s)); margin: 1.5mm 0 0; }
* { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
table.dt td.f { background: #e3e3e3; }
table.dt .fh { font-weight: normal; font-size: calc(10pt * var(--s)); }
table.dt td.rn, table.dt tr.cl td { border: none; color: #555; font-size: calc(9pt * var(--s)); text-align: center; padding: 0 1mm; background: none; }
"""


def plain_card(dars, mavzu, k, v):
    """Izohsiz varaqcha: sarlavha, F.I.Sh., mavzu, jadval va bitta qator izoh."""
    note = '<p class="note"><b>Izoh:</b> %s</p>' % v["note"] if v.get("note") else ""
    return ('<div class="half"><div class="top"><span><b>%s-dars.</b> %s</span><span class="var">%d-variant</span></div>'
            '<div class="who">F.I.Sh.: ____________________________ &nbsp; Guruh: ______ &nbsp; Sana: ________</div>'
            '<p class="pmavzu">Mavzu: <b>%s</b></p>%s%s</div>'
            % (dars, html.escape(mavzu), k, v["mavzu"], v.get("extra", ""), note))


def make_pdf(out_pdf, dars, mavzu, variants, plain=False):
    out_pdf = Path(out_pdf)
    pages = []
    mk = plain_card if plain else card
    for i in range(0, len(variants), 2):
        halves = [mk(dars, mavzu, i + j + 1, v) for j, v in enumerate(variants[i:i + 2])]
        pages.append('<div class="page">%s<div class="cut"><span>\u2702</span></div></div>' % "".join(halves))
    doc = ('<!doctype html><html lang="uz"><head><meta charset="utf-8"><title>%s-dars variantlar</title><style>%s</style></head>'
           '<body>%s%s</body></html>' % (dars, CSS + (PLAIN_CSS if plain else ""), "".join(pages), FIT_JS))
    return html_to_pdf(doc, out_pdf)


def html_to_pdf(doc, out_pdf):
    out_pdf = Path(out_pdf)
    hp = Path(tempfile.mkdtemp()) / "varaqcha.html"
    hp.write_text(doc, encoding="utf-8")
    if EDGE:
        prof = Path(tempfile.mkdtemp())
        subprocess.run([EDGE, "--headless", "--disable-gpu", "--no-pdf-header-footer", "--virtual-time-budget=4000",
                        "--user-data-dir=%s" % prof, "--print-to-pdf=%s" % out_pdf, hp.as_uri()],
                       capture_output=True, timeout=120)
        shutil.rmtree(prof, ignore_errors=True)
    shutil.rmtree(hp.parent, ignore_errors=True)
    return out_pdf
