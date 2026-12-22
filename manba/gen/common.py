"""Umumiy shablonlar: sarlavha, navigatsiya, footer, bo'limlar (dizayn: «Umumiy fizika» elektron darsligi asosida)."""
import html as _h

SITE = "Fizika 8"
AUTHOR = "Meliqo‘ziyev D.J."
AUTHOR_FULL = "Meliqo‘ziyev D.J."
CODE = "8-sinf"

NAV = [
    ("index.html#mavzular", "Mavzular"),
    ("laboratoriya.html", "3D laboratoriya"),
    ("masalalar.html", "Masalalar"),
    ("natijalarim.html", "Natijalarim"),
    ("oqituvchi.html", "O‘qituvchi uchun"),
    ("annotatsiya.html", "Darslik haqida"),
]

HEAD_JS = r"""<script>(function(){var d=document.documentElement,l=null,m=null;try{d.dataset.theme=localStorage.getItem('yaf-theme')||'light';}catch(e){d.dataset.theme='light';}try{m=location.search.match(/[?&]lang=(uz|ru|en)\b/);l=m?m[1]:localStorage.getItem('f8-lang');if(m)localStorage.setItem('f8-lang',l);}catch(e){}if(l==='ru'||l==='en'){d.dataset.lang=l;d.lang=l;d.classList.add('i18n-wait');}else d.dataset.lang='uz';try{if(localStorage.getItem('f8-alif')==='new')d.classList.add('alif-new');}catch(e){}document.cookie='googtrans=; path=/; expires=Thu, 01 Jan 1970 00:00:00 GMT';})();</script><style>html.i18n-wait body{visibility:hidden}</style>"""
esc = _h.escape
V = "2"  # kesh versiyasi


def head(title, desc, katex=True, extra_css=True, body_cls=""):
    k = ""
    if katex:
        k = ('<link rel="stylesheet" href="vendor/katex/katex.min.css">\n'
             '<script defer src="vendor/katex/katex.min.js"></script>\n'
             '<script defer src="vendor/katex/contrib/auto-render.min.js"></script>\n')
    return f"""<!doctype html>
<html lang="uz-Latn">
<head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)} — {SITE}</title>
<meta name="description" content="{esc(desc)}">
<meta name="author" content="{AUTHOR_FULL}">
<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:type" content="website">
<link rel="icon" href="img/favicon.svg" type="image/svg+xml">
{HEAD_JS}
<script src="js/alifbo.js?v={V}"></script>
<link rel="stylesheet" href="vendor/fonts/fonts.css?v={V}">
<link rel="stylesheet" href="css/styles.css?v={V}">
{f'<link rel="stylesheet" href="css/darslik.css?v={V}"><link rel="stylesheet" href="css/v3.css?v={V}">' if extra_css else ''}
{k}</head>
<body{f' class="{body_cls}"' if body_cls else ''}>
<a class="skip-link" href="#main">Asosiy mazmunga o‘tish</a>
"""

# Logotip: chiziqli atom belgisi (rangi CSS dagi currentColor dan olinadi)
ATOM = '<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" aria-hidden="true"><ellipse cx="24" cy="24" rx="20" ry="8"/><ellipse cx="24" cy="24" rx="20" ry="8" transform="rotate(60 24 24)"/><ellipse cx="24" cy="24" rx="20" ry="8" transform="rotate(120 24 24)"/><circle cx="24" cy="24" r="3.6"/><circle cx="24" cy="24" r="1.4" fill="currentColor" stroke="none"/></svg>'


def header(active=""):
    links = "".join(
        f'<a href="{h}"{" aria-current=\"page\"" if h == active else ""}>{t}</a>' for h, t in NAV)
    return f"""<header class="site-header"><div class="container navbar"><a class="brand" href="index.html"><span class="brand-mark">{ATOM}</span><span class="brand-txt"><b>FIZIKA · 8-SINF</b><small>Kuzat, o‘lcha, tushuntir · interaktiv 3D darslik</small></span></a><div class="hdr-tools notranslate" translate="no"><div class="lang-switch" role="group" aria-label="Til / Язык / Language"><button type="button" data-lang="uz">UZ</button><button type="button" data-lang="ru">RU</button><button type="button" data-lang="en">EN</button></div><span class="hdr-sep" aria-hidden="true"></span><button class="icon-btn alif-btn" type="button" data-alif aria-pressed="false" aria-label="Yangi alifbo (ö, ş, ç, ğ)" title="Yangi alifbo: ö, ş, ç, ğ"><b>Öş</b></button><button class="icon-btn theme-btn" type="button" aria-label="Kun va tun rejimini almashtirish" title="Kun / tun rejimi"><svg class="moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg><svg class="sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="4.5"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg></button></div><button class="menu-toggle" type="button" aria-label="Menyuni ochish" aria-expanded="false">☰</button></div><div class="nav-row"><div class="container"><nav class="nav-links" aria-label="Asosiy navigatsiya">{links}</nav></div></div></header>
"""


def footer(three=False):
    return f"""<footer class="footer"><div class="container">{SITE} — 8-sinf o‘quvchilari uchun interaktiv elektron darslik · © 2026 · Elektron nashr tuzuvchisi: <a href="index.html#muallif">{AUTHOR}</a> · Litsenziya: <a rel="license noopener" href="https://creativecommons.org/licenses/by-nc-sa/4.0/" target="_blank">CC BY-NC-SA 4.0</a></div></footer>
{'<script src="vendor/three/three.min.js" defer></script><script src="js/lab3d.js?v=' + V + '" defer></script><script src="js/sahna8.js?v=' + V + '" defer></script><script src="js/sahna8b.js?v=' + V + '" defer></script>' if three else ''}<script src="js/f8.js?v={V}" defer></script><script src="js/darslik8.js?v={V}" defer></script>
<script src="js/app.js?v={V}" defer></script>
</body></html>
"""


SPEAKER = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M11 5 6 9H2v6h4l5 4V5z"/><path d="M15.5 8.5a5 5 0 0 1 0 7M19 5a10 10 0 0 1 0 14"/></svg>'


def hero(crumbs, badge, title, lead="", chips=(), read=None):
    cr = " / ".join(f'<a href="{h}">{t}</a>' if h else f"<span>{t}</span>" for h, t in crumbs)
    ch = "".join(f'<span class="chip {cls}">{t}</span>' for cls, t in chips)
    tools = f'<div class="hero-tools"><button class="voice-btn" type="button" data-f8-listen aria-label="Mavzuni ovozli tinglash">{SPEAKER}<span>Tinglash</span></button></div>' if read else ""
    return f"""<section class="page-hero"><div class="container">{tools}<nav class="crumbs" aria-label="Yo‘l">{cr}</nav><div class="eyebrow" style="margin-top:1rem">{badge}</div><h1>{title}</h1>{f'<p class="lead">{lead}</p>' if lead else ''}<div class="chips">{ch}</div></div></section>
"""


def sec(sid, num, title, body, cls=""):
    n = f'<span class="num">{num}</span>' if num else ""
    return f'<section class="doc-sec{(" " + cls) if cls else ""}" id="{sid}"><h2>{n}{title}</h2>{body}</section>\n'


def doc(toc, sections, pager=""):
    t = "".join(f'<li><a href="#{i}">{n}</a></li>' for i, n in toc)
    return f"""<div class="container doc-layout"><aside class="toc" aria-label="Sahifa mundarijasi"><h2>Mundarija</h2><ol>{t}</ol></aside><div class="doc">{''.join(sections)}{pager}</div></div>
"""


def prompt(pid, text):
    return f'<div class="prompt-box"><button class="secondary copy" type="button" data-copy="{pid}">Nusxalash</button><pre id="{pid}">{esc(text)}</pre></div>'


def ul(items, ordered=False):
    tag = "ol" if ordered else "ul"
    return f"<{tag}>" + "".join(f"<li>{i}</li>" for i in items) + f"</{tag}>"


def table(head_, rows):
    h = "".join(f"<th>{c}</th>" for c in head_)
    r = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in row) + "</tr>" for row in rows)
    return f'<div class="tw"><table class="t"><thead><tr>{h}</tr></thead><tbody>{r}</tbody></table></div>'


def card_link(href, badge, title, text):
    return f'<a class="card" href="{href}"><span class="badge">{badge}</span><h3>{title}</h3><p class="muted">{text}</p></a>'
