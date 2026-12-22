# -*- coding: utf-8 -*-
"""iOS qatlamini sahifaga joylash.

    from ios import inject
    html = inject(html, num="19-dars", title="Chop etish", back="../index.html")

<!-- TAT_IOS_START --> ... <!-- TAT_IOS_END --> bloki </head> oldiga qo'yiladi (bor bo'lsa almashtiriladi):
ios.css (<style>) va ios.js (<script>) inline, internetsiz ishlaydi.
Sahifa ikonkasi ham shu blokda: platforma logosi (TAT darslar/favicon.ico), sahifaning eski ikonkasi olib tashlanadi.
Majburiy qorong'i rejim (data-theme="dark", color-scheme:dark !important, 'tat-theme'='dark' skripti) olib tashlanadi.
"""
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
START, END = "<!-- TAT_IOS_START -->", "<!-- TAT_IOS_END -->"


ICON = re.compile(r'[ \t]*<link\s+rel="(?:shortcut )?icon"(?:"[^"]*"|[^">])*>\n?')


def icon_root(back):
    """'TAT darslar/' ga nisbiy yo'l: back mundarijaga olib borsa, o'shandan; aks holda bir papka yuqori."""
    m = re.match(r"(?:\.\./)+", back or "")
    return m.group(0) if m else "../"


def block(cfg, root=None):
    """root: 'TAT darslar/' ga nisbiy yo'l, back undan chiqarib bo'lmasa beriladi (masalan "../../")."""
    root = root or icon_root(cfg.get("back"))
    css = (HERE / "ios.css").read_text(encoding="utf-8")
    js = (HERE / "ios.js").read_text(encoding="utf-8")
    conf = json.dumps({k: v for k, v in cfg.items() if v is not None}, ensure_ascii=False).replace("</", "<\\/")
    return (f'{START}\n<link rel="icon" href="{root}favicon.ico">\n<style id="tat-ios">\n{css}</style>\n'
            f'<script>window.TAT_IOS = {conf};\n{js}</script>\n{END}')


FORCE_DARK_SCRIPT = re.compile(r"<script\b[^>]*>(?:(?!</script>).){0,2500}?setItem\(\s*['\"]tat[-_]theme['\"]\s*,\s*['\"]dark['\"](?:(?!</script>).)*</script>", re.S)
FORCE_DARK_CSS = re.compile(r"[^{}<>]*\{\s*color-scheme\s*:\s*dark\s*!important;?\s*\}")


def strip_force_dark(html):
    html = re.sub(r'(<html\b[^>]*?)\s+data-theme="dark"', r"\1", html, count=1)
    html = re.sub(r'(<html\b[^>]*?)\s+class="dark"', r"\1", html, count=1)
    html = FORCE_DARK_SCRIPT.sub("", html)
    html = FORCE_DARK_CSS.sub("", html)
    return html


def inject(html, num=None, title=None, back="../index.html", root=None, **extra):
    """num: '19-dars', title: dars mavzusi, back: mundarijaga nisbiy yo'l. root: block() ga qarang.
    extra: sections, sectionTitle, after, noNav."""
    html = re.sub(re.escape(START) + r".*?" + re.escape(END) + r"\n?", "", html, flags=re.S)
    html = ICON.sub("", html)
    html = strip_force_dark(html)
    cfg = dict(num=num, title=title, back=back, **extra)
    i = html.lower().find("</head>")
    if i < 0:
        raise ValueError("</head> topilmadi")
    return html[:i] + block(cfg, root) + "\n" + html[i:]
