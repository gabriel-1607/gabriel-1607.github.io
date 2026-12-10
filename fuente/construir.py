#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Genera el sitio estático a partir de los datos de fuente/contenido/.

Uso, desde la raíz del repositorio:
    python3 fuente/construir.py            # escribe el sitio en la raíz del repositorio
    python3 fuente/construir.py salida/     # o en otra carpeta

Solo usa la biblioteca estándar de Python 3.9+. Las páginas se escriben como
carpetas con index.html (URL limpias). Los archivos que generó la vez anterior y
que ya no existen en los datos se borran (lista en datos/manifiesto.json).
"""
import datetime as _dt
import html
import json
import os
import re
import shutil
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)

from contenido.base import (t, LANGS, LANG_NAMES, LOCALE, BASE_URL, UPDATED, PERSONA, PTYPES, PTYPE_HELP,  # noqa: E402
                            PAGES, NAV_MAIN, NAV_MORE, UI, MONTHS)
from contenido.trayectoria import EXPERIENCIA  # noqa: E402
from contenido.formacion import FORMACION  # noqa: E402
from contenido.proyectos import PROYECTOS, CATS, STATUS  # noqa: E402
from contenido.habilidades import HABILIDADES, IDIOMAS  # noqa: E402
from contenido.otros import PORTADA, DOCENCIA, TECNOLOGIA, SERVICIOS, FAQ, CRONOLOGIA, CIFRAS  # noqa: E402

RAIZ = os.path.dirname(AQUI)
OUT = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else RAIZ
ASSETS_SRC = os.environ.get("ASSETS_SRC")  # solo para construir fuera del repositorio
HOY = _dt.date.fromisoformat(UPDATED)

E = lambda s: html.escape(str(s), quote=True)  # noqa: E731


def L(x, lang):
    """Texto en el idioma pedido (acepta dict de idiomas, str o None)."""
    if x is None:
        return ""
    if isinstance(x, dict):
        return x.get(lang) or x.get("es") or ""
    return str(x)


def rel(frm, to):
    return ("../" * frm.count("/") + to) or "./"


# --------------------------------------------------------------------------- fechas
def fmt_date(d, lang):
    if not d:
        return L(UI["present"], lang)
    parts = d.split("-")
    if len(parts) == 1:
        return parts[0]
    y, m = int(parts[0]), int(parts[1])
    if len(parts) == 3:
        day = int(parts[2])
        mon = MONTHS[lang][m - 1]
        return {"es": f"{day} {mon} {y}", "en": f"{day} {mon} {y}", "fr": f"{day} {mon} {y}"}[lang]
    return f"{MONTHS[lang][m - 1]} {y}"


def fmt_range(a, b, lang):
    if a and b and a == b:
        return fmt_date(a, lang)
    if not a and b:
        return fmt_date(b, lang)
    if not a and not b:
        return ""
    return f"{fmt_date(a, lang)} – {fmt_date(b, lang)}"


def months_between(a, b):
    if not a or len(a.split("-")) < 2:
        return None
    y1, m1 = map(int, a.split("-")[:2])
    if b and len(b.split("-")) >= 2:
        y2, m2 = map(int, b.split("-")[:2])
    elif not b:
        y2, m2 = HOY.year, HOY.month
    else:
        return None
    return (y2 - y1) * 12 + (m2 - m1) + 1


def fmt_duration(a, b, lang):
    n = months_between(a, b)
    if not n:
        return ""
    y, m = divmod(n, 12)
    out = []
    if y:
        out.append(f"{y} {L(UI['year'], lang) if y == 1 else L(UI['years'], lang)}")
    if m:
        out.append(f"{m} {L(UI['month'], lang) if m == 1 else L(UI['months'], lang)}")
    sep = {"es": " y ", "en": " and ", "fr": " et "}[lang]
    return sep.join(out)


def sort_key(item):
    end = item.get("end")
    start = item.get("start") or ""
    return (end is None, end or "", start)


# --------------------------------------------------------------------------- rutas
PARENT = {"exp": "trayectoria", "edu": "formacion", "proj": "proyectos", "skill": "habilidades", "lang": "idiomas"}
KIND_UI = {"exp": "kind_exp", "edu": "kind_edu", "proj": "kind_proj", "skill": "kind_skill", "lang": "kind_lang"}


def page_path(key, lang):
    return L(PAGES[key]["path"], lang)


def detail_path(kind, slug, lang):
    return page_path(PARENT[kind], lang) + slug + "/"


EXP = {e["slug"]: e for e in EXPERIENCIA}
EDU = {f["slug"]: f for f in FORMACION}
PROJ = {p["slug"]: p for p in PROYECTOS}
SKILL = {s["slug"]: s for s in HABILIDADES}
LANGI = {i["slug"]: i for i in IDIOMAS}
BY_KIND = {"exp": EXP, "edu": EDU, "proj": PROJ, "skill": SKILL, "lang": LANGI}


def item_title(kind, obj, lang):
    if kind == "exp":
        return L(obj["role"], lang)
    if kind == "edu":
        return L(obj["program"], lang)
    if kind == "proj":
        return L(obj["name"], lang)
    if kind == "skill":
        return L(obj["title"], lang)
    if kind == "lang":
        return L(obj["name"], lang)
    return ""


def find_any(slug):
    """Busca un slug en proyectos, puestos o formación (para enlaces de «dónde lo usé»)."""
    for kind in ("proj", "exp", "edu"):
        if slug in BY_KIND[kind]:
            return kind, BY_KIND[kind][slug]
    return None, None


# --------------------------------------------------------------------------- iconos
ICONS = {
    "book": '<path d="M4 5.5A2.5 2.5 0 0 1 6.5 3H20v15H6.5A2.5 2.5 0 0 0 4 20.5z"/><path d="M4 20.5A2.5 2.5 0 0 0 6.5 23H20v-5"/>',
    "code": '<path d="m8 8-5 4 5 4"/><path d="m16 8 5 4-5 4"/><path d="m14 4-4 16"/>',
    "net": '<circle cx="12" cy="5" r="2.5"/><circle cx="5" cy="19" r="2.5"/><circle cx="19" cy="19" r="2.5"/><path d="M12 7.5v4.5M12 12l-5.3 4.8M12 12l5.3 4.8"/>',
    "pin": '<path d="M12 22s7-6.2 7-12a7 7 0 1 0-14 0c0 5.8 7 12 7 12z"/><circle cx="12" cy="10" r="2.5"/>',
    "cal": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
    "chat": '<path d="M21 12a8.5 8.5 0 0 1-12.6 7.4L3 21l1.6-5.2A8.5 8.5 0 1 1 21 12z"/>',
    "in": '<rect x="3" y="3" width="18" height="18" rx="3"/><path d="M8 10v7M8 7v.01M12 17v-4a2 2 0 0 1 4 0v4M12 10v7"/>',
    "gh": '<path d="M9 19c-4 1.5-4-2-6-2.5m12 5v-3.5a3 3 0 0 0-.9-2.4c3-.3 6.1-1.5 6.1-6.6a5.2 5.2 0 0 0-1.4-3.6 4.8 4.8 0 0 0-.1-3.6s-1.1-.3-3.7 1.4a12.6 12.6 0 0 0-6.6 0C6.8 2.5 5.7 2.8 5.7 2.8a4.8 4.8 0 0 0-.1 3.6A5.2 5.2 0 0 0 4.2 10c0 5.1 3.1 6.3 6.1 6.6a3 3 0 0 0-.9 2.4V22"/>',
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "ext": '<path d="M14 4h6v6M20 4l-9 9"/><path d="M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5"/>',
    "search": '<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/>',
    "moon": '<path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/>',
    "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>',
    "info": '<circle cx="12" cy="12" r="9"/><path d="M12 11v6M12 7.5v.01"/>',
    "print": '<path d="M7 9V3h10v6"/><rect x="3" y="9" width="18" height="8" rx="2"/><path d="M7 14h10v7H7z"/>',
    "up": '<path d="m6 15 6-6 6 6"/>',
    "left": '<path d="m15 6-6 6 6 6"/>',
    "right": '<path d="m9 6 6 6-6 6"/>',
    "cap": '<path d="m2 9 10-5 10 5-10 5z"/><path d="M6 11v5c0 1.5 3 3 6 3s6-1.5 6-3v-5"/>',
    "lyre": '<path d="M7 4c-2 3-2 7 0 10M17 4c2 3 2 7 0 10M7 14h10M9 14v6M15 14v6M8 20h8M10 6v8M12 5v9M14 6v8"/>',
    "data": '<ellipse cx="12" cy="6" rx="8" ry="3"/><path d="M4 6v6c0 1.7 3.6 3 8 3s8-1.3 8-3V6M4 12v6c0 1.7 3.6 3 8 3s8-1.3 8-3v-6"/>',
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/>',
}


def icon(name, cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<svg{c} viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>'


MONOGRAM = ('<svg viewBox="0 0 48 48" aria-hidden="true"><rect x="1.5" y="1.5" width="45" height="45" rx="11" fill="var(--brand)"/>'
            '<rect x="5" y="5" width="38" height="38" rx="8" fill="none" stroke="var(--bg)" stroke-opacity=".45" stroke-width="1"/>'
            '<text x="24" y="31.5" text-anchor="middle" font-family="Source Serif 4, Georgia, serif" font-weight="600" font-size="20" fill="var(--bg)">GA</text></svg>')

MEANDER = ('<div class="meander" aria-hidden="true"><svg preserveAspectRatio="none"><defs><pattern id="mq" width="28" height="14" patternUnits="userSpaceOnUse">'
           '<path d="M0 13h7V3h14v7h-7V6.5" fill="none" stroke="currentColor" stroke-width="1.4"/><path d="M21 13h7" stroke="currentColor" stroke-width="1.4"/></pattern></defs>'
           '<rect width="100%" height="14" fill="url(#mq)"/></svg></div>')


def seal(lang):
    ring = {"es": "GABRIEL AMBROSINI CABRERA · DOCENCIA · HUMANIDADES · TECNOLOGÍA · ",
            "en": "GABRIEL AMBROSINI CABRERA · TEACHING · HUMANITIES · TECHNOLOGY · ",
            "fr": "GABRIEL AMBROSINI CABRERA · ENSEIGNEMENT · LETTRES · TECHNOLOGIE · "}[lang]
    return ('<div class="seal" aria-hidden="true"><svg viewBox="0 0 320 320">'
            '<defs><path id="ring" d="M160,160 m-122,0 a122,122 0 1,1 244,0 a122,122 0 1,1 -244,0"/></defs>'
            '<circle cx="160" cy="160" r="152" fill="var(--surface)" stroke="var(--line-2)"/>'
            '<circle cx="160" cy="160" r="140" fill="none" stroke="var(--gold)" stroke-opacity=".55" stroke-dasharray="2 5"/>'
            '<circle cx="160" cy="160" r="104" fill="var(--bg-2)" stroke="var(--line-2)"/>'
            f'<text font-family="IBM Plex Mono, monospace" font-size="12.4" letter-spacing="3.1" fill="var(--ink-2)"><textPath href="#ring">{E(ring)}</textPath></text>'
            '<text x="160" y="182" text-anchor="middle" font-family="Source Serif 4, Georgia, serif" font-size="74" font-weight="700" fill="var(--brand)">GA</text>'
            '<text x="160" y="214" text-anchor="middle" font-family="Source Serif 4, Georgia, serif" font-style="italic" font-size="15" fill="var(--accent)">docere · aedificare</text>'
            '<path d="M112 112h96" stroke="var(--gold)" stroke-opacity=".7"/><path d="M112 228h96" stroke="var(--gold)" stroke-opacity=".7"/>'
            '</svg></div>')


# --------------------------------------------------------------------------- componentes
def tags(items, cls=""):
    c = f"tag {cls}".strip()
    return "".join(f'<span class="{c}">{E(x)}</span>' for x in items)


def ul(items, lang, cls=""):
    if not items:
        return ""
    c = f' class="{cls}"' if cls else ""
    return f"<ul{c}>" + "".join(f"<li>{E(L(i, lang))}</li>" for i in items) + "</ul>"


def facts(rows):
    rows = [(k, v) for k, v in rows if v]
    if not rows:
        return ""
    return '<dl class="facts">' + "".join(f"<dt>{E(k)}</dt><dd>{v}</dd>" for k, v in rows) + "</dl>"


def stats(items, lang):
    return '<div class="stats">' + "".join(
        f'<div class="stat"><b>{E(L(v, lang))}</b><span>{E(L(lbl, lang))}</span></div>' for v, lbl in items) + "</div>"


def before_after(rows, lang):
    out = '<div class="before-after">'
    for what, a, b in rows:
        out += (f'<div class="ba"><span class="what">{E(L(what, lang))}</span><span class="from">{E(L(a, lang))}</span>'
                f'<span class="arrow" aria-hidden="true">→</span><span class="to">{E(L(b, lang))}</span></div>')
    return out + "</div>"


def acc(summary_title, summary_sub, body, open_=False, id_=""):
    o = " open" if open_ else ""
    i = f' id="{E(id_)}"' if id_ else ""
    s = f'<span class="s">{summary_sub}</span>' if summary_sub else ""
    return f'<details class="acc"{i}{o}><summary><span class="t">{summary_title}</span>{s}</summary><div class="body">{body}</div></details>'


def acc_tools(scope_id, lang):
    return (f'<div class="acc-tools"><button class="btn small" type="button" data-acc-all="{scope_id}">{E(L(UI["open_all"], lang))}</button>'
            f'<button class="btn small" type="button" data-acc-all="{scope_id}" data-mode="close">{E(L(UI["close_all"], lang))}</button></div>')


def note(text, cls=""):
    return f'<div class="note {cls}">{icon("info")}<p>{text}</p></div>'


def links_list(links, lang):
    if not links:
        return ""
    out = '<div class="actions">'
    for i, (label, url) in enumerate(links):
        cls = "btn primary" if i == 0 else "btn"
        out += f'<a class="{cls}" href="{E(url)}" rel="noopener">{E(L(label, lang))} {icon("ext")}</a>'
    return out + "</div>"


def tabs(id_, items):
    """items: [(label, panel_html)]"""
    head = f'<div class="tabs" id="{id_}"><div role="tablist">'
    body = ""
    for i, (label, panel) in enumerate(items):
        sel = "true" if i == 0 else "false"
        head += (f'<button type="button" role="tab" id="{id_}-t{i}" aria-controls="{id_}-p{i}" aria-selected="{sel}" '
                 f'tabindex="{0 if i == 0 else -1}">{E(label)}</button>')
        hidden = "" if i == 0 else " hidden"
        body += f'<div role="tabpanel" id="{id_}-p{i}" aria-labelledby="{id_}-t{i}"{hidden}>{panel}</div>'
    return head + "</div>" + body + "</div>"


def carousel(cards_html, label, lang):
    return (f'<div class="carousel" role="region" aria-roledescription="carousel" aria-label="{E(label)}">'
            f'<div class="track">{"".join(cards_html)}</div>'
            f'<div class="ctl"><div class="dots"></div><div class="arrows">'
            f'<button class="icon-btn" type="button" data-prev aria-label="{E(L(UI["prev"], lang))}">{icon("left")}</button>'
            f'<button class="icon-btn" type="button" data-next aria-label="{E(L(UI["next"], lang))}">{icon("right")}</button>'
            f'</div></div></div>')


def section(id_, num, title, intro, body, cls=""):
    n = f'<span class="num">{E(num)}</span>' if num else ""
    p = f"<p>{intro}</p>" if intro else ""
    return (f'<section class="section {cls}" id="{E(id_)}"><div class="wrap"><div class="sec-head">{n}<h2>{title}</h2>{p}</div>'
            f'{body}</div></section>')


ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII", "XIV", "XV", "XVI"]


def block(id_, i, title, body):
    return f'<section class="block" id="{E(id_)}"><h2><span class="rn">{ROMAN[i]}</span>{E(title)}</h2>{body}</section>'


def toc(entries, lang):
    return (f'<nav class="toc" aria-label="{E(L(UI["on_this_page"], lang))}"><h2>{E(L(UI["on_this_page"], lang))}</h2><ol>'
            + "".join(f'<li><a href="#{E(i)}">{E(tt)}</a></li>' for i, tt in entries) + "</ol></nav>")


def with_toc(entries, content, lang):
    return f'<div class="wrap section"><div class="layout with-toc">{toc(entries, lang)}<div class="main-col">{content}</div></div></div>'


def detail_layout(main, aside):
    return (f'<div class="wrap section"><div class="layout detail"><div class="main-col prose">{main}</div>'
            f'<aside class="aside">{aside}</aside></div></div>')


def box(title, inner):
    return f'<section class="box"><h2>{E(title)}</h2>{inner}</section>'


SEQ = {}


def seq_of(kind):
    if not SEQ:
        SEQ["exp"] = sorted(EXPERIENCIA, key=sort_key, reverse=True)
        SEQ["edu"] = sorted(FORMACION, key=sort_key, reverse=True)
        SEQ["proj"] = list(PROYECTOS)
        SEQ["skill"] = list(HABILIDADES)
        SEQ["lang"] = list(IDIOMAS)
    return SEQ[kind]


def pager(kind, slug, frm, lang):
    seq = seq_of(kind)
    i = [x["slug"] for x in seq].index(slug)
    out = '<nav class="pager" aria-label="pager">'
    if i > 0:
        pv = seq[i - 1]
        out += f'<a class="prev" href="{rel(frm, detail_path(kind, pv["slug"], lang))}"><small>← {E(L(UI["prev"], lang))}</small>{E(item_title(kind, pv, lang))}</a>'
    if i < len(seq) - 1:
        nx = seq[i + 1]
        out += f'<a class="next" href="{rel(frm, detail_path(kind, nx["slug"], lang))}"><small>{E(L(UI["next"], lang))} →</small>{E(item_title(kind, nx, lang))}</a>'
    return out + "</nav>"


def siblings_box(kind, slug, frm, lang):
    lis = ""
    for x in seq_of(kind):
        tt = E(item_title(kind, x, lang))
        if x["slug"] == slug:
            lis += f'<li aria-current="page"><b>{tt}</b></li>'
        else:
            lis += f'<li><a href="{rel(frm, detail_path(kind, x["slug"], lang))}">{tt}</a></li>'
    parent = PARENT[kind]
    more = f'<p style="margin:.9rem 0 0;font-size:.9rem"><a href="{rel(frm, page_path(parent, lang))}">{E(L(PTYPES["panorama"], lang))}: {E(L(PAGES[parent]["title"], lang))} →</a></p>'
    return box(L(PAGES[parent]["title"], lang), f"<ul>{lis}</ul>{more}")


# --------------------------------------------------------------------------- tarjetas
def card_exp(e, frm, lang, show_link=True):
    url = rel(frm, detail_path("exp", e["slug"], lang))
    area = "hum" if e["area"] == "doc" else "brand"
    kicker = L(UI["teaching"] if e["area"] == "doc" else UI["technology"], lang)
    return (f'<article class="card" data-item data-tags="{e["area"]}">'
            f'<span class="kicker">{E(kicker)} · {E(fmt_range(e["start"], e["end"], lang))}</span>'
            f'<h3><a href="{url}">{E(L(e["role"], lang))}</a></h3>'
            f'<p><b>{E(L(e["org"], lang))}</b> · {E(L(e["place"], lang))}</p>'
            f'<p>{E(L(e["summary"], lang))}</p>'
            f'<div class="foot"><span class="tag {area}">{E(L(e["mode"], lang))}</span></div></article>')


def card_proj(p, frm, lang, filterable=False):
    url = rel(frm, detail_path("proj", p["slug"], lang))
    st = p["status"]
    stc = {"on": "on", "wip": "wip", "review": "wip"}.get(st, "")
    dates = fmt_range(p.get("start"), p.get("end"), lang) if (p.get("start") or p.get("end")) else ""
    data = ""
    if filterable:
        tg = [p["cat"]] + [s.split(" ")[0] for s in p["stack"]]
        data = f' data-item data-tags="{E("|".join(tg))}"'
    priv = f'<span class="tag gold">{E({"es": "Interno", "en": "Internal", "fr": "Interne"}[lang])}</span>' if p.get("private") else ""
    return (f'<article class="card"{data}>'
            f'<span class="kicker">{E(L(CATS[p["cat"]], lang))}{(" · " + E(dates)) if dates else ""}</span>'
            f'<h3><a href="{url}">{E(L(p["name"], lang))}</a></h3>'
            f'<p>{E(L(p["summary"], lang))}</p>'
            f'<div class="foot"><span class="status {stc}">{E(L(STATUS[st], lang))}</span>{priv}{tags(p["stack"][:4])}</div></article>')


def card_edu(f, frm, lang):
    url = rel(frm, detail_path("edu", f["slug"], lang))
    area = "hum" if f["area"] == "hum" else "brand"
    return (f'<article class="card" data-item data-tags="{f["area"]}">'
            f'<span class="kicker">{E(fmt_range(f["start"], f["end"], lang))}</span>'
            f'<h3><a href="{url}">{E(L(f["program"], lang))}</a></h3>'
            f'<p><b>{E(L(f["inst"], lang))}</b></p><p>{E(L(f["summary"], lang))}</p>'
            f'<div class="foot"><span class="tag {area}">{E(L(f["status"], lang))}</span></div></article>')


def evidence_links(slugs, frm, lang):
    out = []
    for s in slugs:
        kind, obj = find_any(s)
        if not obj:
            continue
        out.append(f'<a class="tag brand" href="{rel(frm, detail_path(kind, s, lang))}">{E(item_title(kind, obj, lang))}</a>')
    return '<div class="chips" style="gap:.4rem">' + "".join(out) + "</div>" if out else ""


# --------------------------------------------------------------------------- página
TXT_JS = lambda lang: json.dumps({  # noqa: E731
    "slide": L(UI["slide"], lang), "results": L(UI["results"], lang),
    "searchError": L(UI["search_error"], lang), "copied": L(UI["copied"], lang)}, ensure_ascii=False)


def head_tags(lang, path, paths, title, desc, ptype, extra_ld=None):
    full_title = title if title == PERSONA["nombre"] else f"{title} · {PERSONA['nombre']}"
    alt = "".join(f'<link rel="alternate" hreflang="{lg}" href="{BASE_URL}{paths[lg]}">' for lg in LANGS)
    alt += f'<link rel="alternate" hreflang="x-default" href="{BASE_URL}{paths["es"]}">'
    og_loc = "".join(f'<meta property="og:locale:alternate" content="{LOCALE[lg]}">' for lg in LANGS if lg != lang)
    ld = ""
    if extra_ld:
        ld = f'<script type="application/ld+json">{json.dumps(extra_ld, ensure_ascii=False)}</script>'
    pre = rel(path, "")
    theme_js = ("(()=>{try{var t=localStorage.getItem('tema');if(t){document.documentElement.dataset.theme=t}"
                "else if(matchMedia('(prefers-color-scheme: dark)').matches){document.documentElement.dataset.theme='dark'}}catch(e){}})();")
    return f"""<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(full_title)}</title>
<meta name="description" content="{E(desc)}">
<meta name="author" content="{E(PERSONA['nombre_completo'])}">
<meta name="page-type" content="{E(ptype)}">
<link rel="canonical" href="{BASE_URL}{path}">
{alt}
<meta property="og:type" content="{'profile' if path == paths['es'] and not path else 'website'}">
<meta property="og:title" content="{E(full_title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{BASE_URL}{path}">
<meta property="og:image" content="{BASE_URL}assets/img/og.png">
<meta property="og:locale" content="{LOCALE[lang]}">{og_loc}
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#f6f2ea" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#111315" media="(prefers-color-scheme: dark)">
<link rel="icon" href="{pre if pre != './' else ''}assets/img/favicon.svg" type="image/svg+xml">
<link rel="icon" href="{pre if pre != './' else ''}assets/img/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="{pre if pre != './' else ''}assets/img/apple-touch-icon.png">
<link rel="stylesheet" href="{pre if pre != './' else ''}assets/css/fuentes.css">
<link rel="stylesheet" href="{pre if pre != './' else ''}assets/css/sitio.css">
<link rel="alternate" type="application/json" href="{pre if pre != './' else ''}datos/perfil.json" title="perfil.json">
<script>{theme_js}</script>
{ld}"""


def header(lang, path, paths, section_key):
    home = rel(path, page_path("inicio", lang))
    nav = ""
    for k in NAV_MAIN:
        cur = ' aria-current="page"' if page_path(k, lang) == path else (' class="is-section"' if k == section_key else "")
        nav += f'<a href="{rel(path, page_path(k, lang))}"{cur}>{E(L(PAGES[k]["nav"], lang))}</a>'
    more = ""
    for k in NAV_MORE:
        cur = ' aria-current="page"' if page_path(k, lang) == path else ""
        more += f'<a href="{rel(path, page_path(k, lang))}"{cur}>{E(L(PAGES[k]["nav"], lang))}<small>{E(L(PTYPES[PAGES[k]["type"]], lang))}</small></a>'
    nav += (f'<div class="menu"><button class="more" type="button" aria-expanded="false" aria-haspopup="true">{E(L(UI["more"], lang))} ▾</button>'
            f'<div class="menu-panel">{more}</div></div>')
    langs = ""
    for lg in LANGS:
        cur = ' aria-current="true"' if lg == lang else ""
        langs += f'<a href="{rel(path, paths[lg])}" hreflang="{lg}" lang="{lg}"{cur} title="{E(LANG_NAMES[lg])}">{lg.upper()}</a>'
    return f"""<header class="site-head"><div class="wrap">
<a class="brand" href="{home}">{MONOGRAM}<span class="bt"><b>Gabriel Ambrosini</b><span class="bs">{E(L(UI['brand_sub'], lang))}</span></span></a>
<nav class="nav" aria-label="{E(L(UI['menu'], lang))}">{nav}</nav>
<div class="tools">
<a class="icon-btn" href="{rel(path, page_path('buscar', lang))}" aria-label="{E(L(UI['search'], lang))}">{icon('search')}</a>
<div class="langs" role="group" aria-label="{E(L(UI['lang_label'], lang))}">{langs}</div>
<button class="icon-btn" id="tema" type="button" aria-label="{E(L(UI['theme'], lang))}" aria-pressed="false">{icon('moon')}</button>
<button class="icon-btn burger" id="menu-movil" type="button" aria-label="{E(L(UI['menu'], lang))}" aria-expanded="false">{icon('menu')}</button>
</div></div></header>"""


def footer(lang, path):
    def lk(k):
        return f'<li><a href="{rel(path, page_path(k, lang))}">{E(L(PAGES[k]["nav"], lang))}</a></li>'
    pre = rel(path, "")
    pre = "" if pre == "./" else pre
    return f"""<footer class="site-foot"><div class="wrap">
<div class="foot-grid">
<div><h2>{E(L(UI['footer_profile'], lang))}</h2><ul>{''.join(lk(k) for k in ['docencia', 'tecnologia', 'trayectoria', 'formacion', 'proyectos'])}</ul></div>
<div><h2>{E(L(UI['footer_site'], lang))}</h2><ul>{''.join(lk(k) for k in ['habilidades', 'idiomas', 'servicios', 'cv', 'buscar', 'mapa'])}</ul></div>
<div><h2>{E(L(UI['footer_data'], lang))}</h2><ul>{lk('ficha')}{lk('cronologia')}<li><a href="{pre}datos/perfil.json">{E(L(UI['json'], lang))}</a></li><li><a href="{pre}llms.txt">llms.txt</a></li></ul></div>
<div><h2>{E(L(UI['footer_contact'], lang))}</h2><ul>
<li><a href="mailto:{PERSONA['correo']}">{E(PERSONA['correo'])}</a></li>
<li><a href="{PERSONA['whatsapp_url']}" rel="noopener">WhatsApp {E(PERSONA['whatsapp'])}</a></li>
<li><a href="{PERSONA['linkedin']}" rel="noopener">LinkedIn</a></li>
<li><a href="{PERSONA['github']}" rel="noopener">GitHub</a></li>
<li>{E(L(PERSONA['ciudad'], lang))}</li></ul></div>
</div>
<div class="colophon"><span>© 2026 {E(PERSONA['nombre_completo'])} · {E(L(UI['updated'], lang))}</span><span>{E(L(UI['colophon'], lang))}</span></div>
</div></footer>"""


def hero(lang, path, title, lead, ptype, crumbs=None, kind_label=None, meta=None, actions=""):
    cr = ""
    if crumbs:
        cr = '<nav class="crumbs" aria-label="breadcrumb"><ol>' + "".join(
            f'<li><a href="{rel(path, p)}">{E(lbl)}</a></li>' for lbl, p in crumbs) + f'<li aria-current="page">{E(title)}</li></ol></nav>'
    kl = f"<span>{E(kind_label)}</span>" if kind_label else ""
    mt = ""
    if meta:
        mt = '<div class="meta-row">' + "".join(f"<span>{icon(i)}{v}</span>" for i, v in meta if v) + "</div>"
    ld = f'<p class="lead">{lead}</p>' if lead else ""
    return (f'<div class="hero"><div class="wrap">{cr}<div class="eyebrow"><span class="ptype t-{ptype}" title="{E(L(PTYPE_HELP[ptype], lang))}">'
            f'{E(L(PTYPES[ptype], lang))}</span>{kl}</div><h1>{E(title)}</h1>{ld}{mt}{actions}</div></div>')


PAGES_BUILT = []  # para el mapa, el buscador y el sitemap


def write_page(lang, path, paths, title, desc, ptype, body, section_key=None, kind="page", ld=None, hero_html=None):
    doc = f"""<!DOCTYPE html>
<html lang="{lang}" data-theme="light">
<head>
{head_tags(lang, path, paths, title, desc, ptype, ld)}
</head>
<body>
<a class="skip" href="#contenido">{E(L(UI['skip'], lang))}</a>
{header(lang, path, paths, section_key)}
<main id="contenido">
{hero_html or ''}
{body}
</main>
{footer(lang, path)}
<a class="icon-btn to-top" href="#contenido" aria-label="{E(L(UI['to_top'], lang))}">{icon('up')}</a>
<script>window.SITIO_TXT={TXT_JS(lang)};</script>
<script src="{'' if rel(path, '') == './' else rel(path, '')}assets/js/sitio.js" defer></script>
</body>
</html>
"""
    target = os.path.join(OUT, path, "index.html")
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(doc)
    GENERATED.add(os.path.relpath(target, OUT))
    PAGES_BUILT.append({"lang": lang, "path": path, "title": title, "desc": desc, "ptype": ptype, "kind": kind,
                        "text": text_of(body)})


def text_of(fragment):
    s = re.sub(r"<(script|style|svg)[\s\S]*?</\1>", " ", fragment)
    s = re.sub(r"<[^>]+>", " ", s)
    s = html.unescape(s)
    return re.sub(r"\s+", " ", s).strip()


GENERATED = set()


def all_paths_for(kind, slug=None, key=None):
    if key:
        return {lg: page_path(key, lg) for lg in LANGS}
    return {lg: detail_path(kind, slug, lg) for lg in LANGS}


# =========================================================================== PÁGINAS
def build_home(lang):
    key = "inicio"
    paths = all_paths_for(None, key=key)
    path = paths[lang]
    P = PORTADA
    actions = (f'<div class="actions"><a class="btn primary" href="{rel(path, page_path("docencia", lang))}">{icon("book")}{E(L(PAGES["docencia"]["title"], lang))}</a>'
               f'<a class="btn primary" href="{rel(path, page_path("tecnologia", lang))}">{icon("code")}{E(L(PAGES["tecnologia"]["title"], lang))}</a>'
               f'<a class="btn" href="{rel(path, page_path("trayectoria", lang))}">{E(L(PAGES["trayectoria"]["title"], lang))}</a>'
               f'<a class="btn" href="{rel(path, page_path("contacto", lang))}">{E(L(PAGES["contacto"]["title"], lang))}</a></div>')
    hero_html = (f'<div class="hero home"><div class="wrap home-hero"><div>'
                 f'<div class="eyebrow"><span class="ptype t-resumen">{E(L(PTYPES["resumen"], lang))}</span><span>{E(L(PERSONA["ciudad"], lang))}</span></div>'
                 f'<p class="tagline">{E(L(P["tagline"], lang))}</p>'
                 f'<h1>Gabriel Ambrosini Cabrera<small>{E(L(P["h1_sub"], lang))}</small></h1>'
                 f'<p class="lead">{E(L(P["lead"], lang))}</p>{actions}</div>{seal(lang)}</div></div>')

    # Facetas
    doc_roles = [e for e in EXPERIENCIA if e["area"] == "doc"]
    facet_doc = (f'<article class="card facet hum"><div class="ico">{icon("lyre")}</div><span class="kicker">{E(L(UI["teaching"], lang))} · {E(L(UI["humanities"], lang))}</span>'
                 f'<h3><a href="{rel(path, page_path("docencia", lang))}">{E(L(PAGES["docencia"]["title"], lang))}</a></h3>'
                 f'<p>{E(L(PAGES["docencia"]["desc"], lang))}</p>'
                 + ul([e["role"] for e in doc_roles], lang) +
                 f'<span class="go">{E(L(UI["see_all"], lang))} {icon("arrow")}</span></article>')
    facet_tec = (f'<article class="card facet"><div class="ico">{icon("code")}</div><span class="kicker">{E(L(UI["technology"], lang))}</span>'
                 f'<h3><a href="{rel(path, page_path("tecnologia", lang))}">{E(L(PAGES["tecnologia"]["title"], lang))}</a></h3>'
                 f'<p>{E(L(PAGES["tecnologia"]["desc"], lang))}</p>'
                 + ul([t("Full-cycle, full-stack (Django)", "Full-cycle, full-stack (Django)", "Full-cycle, full-stack (Django)"),
                       t("Redes e infraestructura de TI", "Network and IT infrastructure", "Réseaux et infrastructure informatique"),
                       t("Microsoft 365, servidores y monitoreo", "Microsoft 365, servers and monitoring", "Microsoft 365, serveurs et supervision")], lang) +
                 f'<span class="go">{E(L(UI["see_all"], lang))} {icon("arrow")}</span></article>')
    body = section("facetas", "I", E({"es": "Dos oficios, una misma forma de trabajar", "en": "Two trades, one way of working", "fr": "Deux métiers, une même façon de travailler"}[lang]),
                   E({"es": "Enseño y construyo sistemas con el mismo método: entender el todo, ir a la fuente y dejar todo explicado para el siguiente.",
                      "en": "I teach and build systems with the same method: understand the whole, go to the source and leave everything explained for the next person.",
                      "fr": "J’enseigne et je construis des systèmes avec la même méthode : comprendre l’ensemble, aller à la source et tout laisser expliqué pour la personne suivante."}[lang]),
                   f'<div class="grid c2">{facet_doc}{facet_tec}</div>')
    body += section("cifras", "II", E({"es": "En cifras", "en": "In figures", "fr": "En chiffres"}[lang]), "", stats(P["stats"], lang), "tint")
    cards = [card_proj(PROJ[s], path, lang) for s in P["featured"]]
    body += section("destacados", "III", E({"es": "Proyectos destacados", "en": "Featured projects", "fr": "Projets à la une"}[lang]),
                    f'<a href="{rel(path, page_path("proyectos", lang))}">{E(L(UI["see_all"], lang))} →</a>',
                    carousel(cards, {"es": "Proyectos destacados", "en": "Featured projects", "fr": "Projets à la une"}[lang], lang))
    # Cómo está organizado
    types = ""
    examples = {
        "resumen": ["docencia", "tecnologia", "cv"],
        "panorama": ["trayectoria", "proyectos", "ficha"],
        "ficha": [("exp", "eq-soluciones"), ("proj", "sep"), ("edu", "filosofia")],
    }
    for pt in ("resumen", "panorama", "ficha"):
        ex = []
        for x in examples[pt]:
            if isinstance(x, tuple):
                ex.append(f'<a href="{rel(path, detail_path(x[0], x[1], lang))}">{E(item_title(x[0], BY_KIND[x[0]][x[1]], lang))}</a>')
            else:
                ex.append(f'<a href="{rel(path, page_path(x, lang))}">{E(L(PAGES[x]["title"], lang))}</a>')
        types += (f'<article class="card"><span class="ptype t-{pt}" style="font:500 .7rem/1 var(--mono);letter-spacing:.12em;text-transform:uppercase;align-self:flex-start">{E(L(PTYPES[pt], lang))}</span>'
                  f'<p>{E(L(PTYPE_HELP[pt], lang))}</p><p>{" · ".join(ex)}</p></article>')
    body += section("organizacion", "IV", E({"es": "Cómo está organizado este sitio", "en": "How this site is organized", "fr": "Comment ce site est organisé"}[lang]),
                    E({"es": "Tres tipos de página. Si buscas un dato concreto, usa el buscador o la ficha de datos.",
                       "en": "Three types of page. If you are after a specific fact, use the search or the fact sheet.",
                       "fr": "Trois types de page. Pour une donnée précise, utilisez la recherche ou la fiche de données."}[lang]),
                    f'<div class="types">{types}</div><div class="actions"><a class="btn" href="{rel(path, page_path("mapa", lang))}">{E(L(PAGES["mapa"]["title"], lang))}</a>'
                    f'<a class="btn" href="{rel(path, page_path("buscar", lang))}">{icon("search")}{E(L(UI["search"], lang))}</a></div>', "tint")
    ld = {"@context": "https://schema.org", "@type": "ProfilePage", "mainEntity": {
        "@type": "Person", "name": PERSONA["nombre_completo"], "alternateName": PERSONA["nombre"], "url": BASE_URL,
        "email": "mailto:" + PERSONA["correo"], "jobTitle": L(PERSONA["titular"], lang),
        "address": {"@type": "PostalAddress", "addressLocality": "Guayaquil", "addressCountry": "EC"},
        "sameAs": [PERSONA["linkedin"], PERSONA["github"]],
        "knowsLanguage": ["es", "en", "fr", "la", "grc", "it"],
        "alumniOf": [{"@type": "CollegeOrUniversity", "name": "Universidad de Murcia"}, {"@type": "CollegeOrUniversity", "name": "ESPOL"}],
    }}
    write_page(lang, path, paths, L(PAGES[key]["title"], lang), L(PAGES[key]["desc"], lang), "resumen", body, key, ld=ld, hero_html=hero_html)


def build_docencia(lang):
    key = "docencia"
    paths = all_paths_for(None, key=key)
    path = paths[lang]
    D = DOCENCIA
    hero_html = hero(lang, path, L(PAGES[key]["title"], lang), E(L(D["lead"], lang)), "resumen",
                     actions=f'<div class="actions"><a class="btn primary" href="https://gabriel-1607.github.io/latin/" rel="noopener">{icon("book")}{E({"es": "Sitio del curso de latín", "en": "Latin course website", "fr": "Site du cours de latin"}[lang])}</a>'
                             f'<a class="btn" href="{rel(path, page_path("cv", lang))}">{E(L(PAGES["cv"]["title"], lang))}</a></div>')
    subj = '<div class="grid c4">' + "".join(
        f'<article class="card"><h3>{E(L(a, lang))}</h3><p>{E(L(b, lang))}</p></article>' for a, b in D["subjects"]) + "</div>"
    body = section("materias", "I", E({"es": "Qué puedo enseñar", "en": "What I can teach", "fr": "Ce que je peux enseigner"}[lang]), "", subj)
    body += section("como", "II", E({"es": "Cómo enseño", "en": "How I teach", "fr": "Comment j’enseigne"}[lang]), "",
                    '<div class="prose">' + ul(D["approach"], lang) + "</div>", "tint")
    roles = [e for e in sorted(EXPERIENCIA, key=sort_key, reverse=True) if e["area"] == "doc"]
    body += section("puestos", "III", E({"es": "Dónde he enseñado", "en": "Where I have taught", "fr": "Où j’ai enseigné"}[lang]), "",
                    '<div class="grid c2">' + "".join(card_exp(e, path, lang) for e in roles) + "</div>")
    edu = [EDU["filosofia"], EDU["murcia"], EDU["shoreless-lake"]]
    body += section("formacion", "IV", E({"es": "Formación humanística", "en": "Humanities education", "fr": "Formation en lettres"}[lang]), "",
                    '<div class="grid c3">' + "".join(card_edu(f, path, lang) for f in edu) + "</div>", "tint")
    langs = '<div class="grid c3">' + "".join(
        f'<article class="card"><span class="kicker">{E(i["native"])}</span><h3><a href="{rel(path, detail_path("lang", i["slug"], lang))}">{E(L(i["name"], lang))}</a></h3><p>{E(L(i["level"], lang))}</p></article>'
        for i in IDIOMAS) + "</div>"
    body += section("idiomas", "V", E(L(PAGES["idiomas"]["title"], lang)), "", langs)
    write_page(lang, path, paths, L(PAGES[key]["title"], lang), L(PAGES[key]["desc"], lang), "resumen", body, key, hero_html=hero_html)


def build_tecnologia(lang):
    key = "tecnologia"
    paths = all_paths_for(None, key=key)
    path = paths[lang]
    T = TECNOLOGIA
    hero_html = hero(lang, path, L(PAGES[key]["title"], lang), E(L(T["lead"], lang)), "resumen",
                     actions=f'<div class="actions"><a class="btn primary" href="{rel(path, page_path("proyectos", lang))}">{icon("code")}{E(L(PAGES["proyectos"]["title"], lang))}</a>'
                             f'<a class="btn" href="{PERSONA["github"]}" rel="noopener">{icon("gh")}GitHub</a>'
                             f'<a class="btn" href="{rel(path, page_path("habilidades", lang))}">{E(L(PAGES["habilidades"]["title"], lang))}</a></div>')
    st = '<div class="grid c2">' + "".join(f'<article class="card"><h3>{E(L(a, lang))}</h3><p>{E(L(b, lang))}</p></article>' for a, b in T["stacks"]) + "</div>"
    body = section("stacks", "I", E({"es": "Con qué trabajo", "en": "What I work with", "fr": "Avec quoi je travaille"}[lang]), "", st)
    eq = EXP["eq-soluciones"]
    body += section("cifras", "II", E({"es": "Mi último puesto, en cifras", "en": "My latest job, in figures", "fr": "Mon dernier poste, en chiffres"}[lang]),
                    E(L(eq["summary"], lang)), stats(eq["figures"], lang) + '<div style="height:1.2rem"></div>' + before_after(eq["before_after"][:4], lang) +
                    f'<div class="actions"><a class="btn" href="{rel(path, detail_path("exp", "eq-soluciones", lang))}">{E(L(UI["see_detail"], lang))} {icon("arrow")}</a></div>', "tint")
    tec_proj = [p for p in PROYECTOS if p["cat"] in ("web", "infra", "oss")]
    body += section("proyectos", "III", E(L(PAGES["proyectos"]["title"], lang)), "",
                    carousel([card_proj(p, path, lang) for p in tec_proj], L(PAGES["proyectos"]["title"], lang), lang))
    sk = '<div class="grid c3">' + "".join(
        f'<article class="card"><h3><a href="{rel(path, detail_path("skill", s["slug"], lang))}">{E(L(s["title"], lang))}</a></h3><p>{E(L(s["intro"], lang))}</p></article>'
        for s in HABILIDADES if s["area"] == "tec") + "</div>"
    body += section("habilidades", "IV", E(L(PAGES["habilidades"]["title"], lang)), "", sk, "tint")
    edu = [EDU["harvard"], EDU["cs50-ai"], EDU["espol"]]
    body += section("formacion", "V", E({"es": "Formación técnica", "en": "Technical education", "fr": "Formation technique"}[lang]), "",
                    '<div class="grid c3">' + "".join(card_edu(f, path, lang) for f in edu) + "</div>")
    write_page(lang, path, paths, L(PAGES[key]["title"], lang), L(PAGES[key]["desc"], lang), "resumen", body, key, hero_html=hero_html)


# ------------------------------------------------------------------ trayectoria
def exp_body(e, frm, lang, level=3):
    """Contenido completo de un puesto (se usa en la ficha y en el panorama)."""
    h = f"h{level}"
    out = ""
    if e.get("context"):
        out += f"<p>{E(L(e['context'], lang))}</p>"
    if e.get("figures"):
        out += stats(e["figures"], lang)
        out += '<div style="height:1.2rem"></div>'
    for sec in e.get("sections", []):
        out += f"<{h}>{E(L(sec['title'], lang))}</{h}>"
        if sec.get("items"):
            out += ul(sec["items"], lang)
        if sec.get("text"):
            out += f"<p>{E(L(sec['text'], lang))}</p>"
    if e.get("before_after"):
        out += f"<{h}>{E(L(UI['before'], lang))} → {E(L(UI['after'], lang))}</{h}>" + before_after(e["before_after"], lang)
    if e.get("tools"):
        out += f"<{h}>{E(L(UI['tools'], lang))}</{h}><div class=\"chips\" style=\"gap:.4rem\">{tags(e['tools'])}</div>"
    return out


def build_trayectoria(lang):
    key = "trayectoria"
    paths = all_paths_for(None, key=key)
    path = paths[lang]
    hero_html = hero(lang, path, L(PAGES[key]["title"], lang), E(L(PAGES[key]["desc"], lang)), "panorama")
    roles = sorted(EXPERIENCIA, key=sort_key, reverse=True)
    entries = []
    content = ""
    groups = [("tec", UI["technology"]), ("doc", UI["teaching"])]
    # resumen en tabla
    rows = "".join(
        f'<tr><td><a href="{rel(path, detail_path("exp", e["slug"], lang))}">{E(L(e["role"], lang))}</a></td><td>{E(L(e["org"], lang))}</td>'
        f'<td>{E(L(UI["teaching"] if e["area"] == "doc" else UI["technology"], lang))}</td><td>{E(fmt_range(e["start"], e["end"], lang))}</td>'
        f'<td>{E(fmt_duration(e["start"], e["end"], lang))}</td></tr>' for e in roles)
    content += block("resumen", 0, {"es": "Todos los puestos", "en": "All jobs", "fr": "Tous les postes"}[lang],
                     f'<div class="table-wrap"><table><thead><tr><th>{E(L(UI["role"], lang))}</th><th>{E(L(UI["org"], lang))}</th><th>{E({"es": "Área", "en": "Area", "fr": "Domaine"}[lang])}</th>'
                     f'<th>{E(L(UI["dates"], lang))}</th><th>{E(L(UI["duration"], lang))}</th></tr></thead><tbody>{rows}</tbody></table></div>')
    entries.append(("resumen", {"es": "Todos los puestos", "en": "All jobs", "fr": "Tous les postes"}[lang]))
    for gi, (area, label) in enumerate(groups, start=1):
        items = [e for e in roles if e["area"] == area]
        scope = f"g-{area}"
        accs = ""
        for e in items:
            sub = f'{E(L(e["org"], lang))} · {E(fmt_range(e["start"], e["end"], lang))} · {E(L(e["place"], lang))}'
            inner = f"<p><b>{E(L(e['summary'], lang))}</b></p>" + exp_body(e, path, lang, 4) + \
                f'<div class="actions"><a class="btn small" href="{rel(path, detail_path("exp", e["slug"], lang))}">{E(L(UI["see_detail"], lang))} {icon("arrow")}</a></div>'
            accs += acc(E(L(e["role"], lang)), sub, inner, open_=(e["slug"] == "eq-soluciones"), id_=e["slug"])
        content += block(scope, gi, L(label, lang), acc_tools(scope, lang) + accs)
        entries.append((scope, L(label, lang)))
    write_page(lang, path, paths, L(PAGES[key]["title"], lang), L(PAGES[key]["desc"], lang), "panorama",
               with_toc(entries, content, lang), key, hero_html=hero_html)


def build_exp_detail(lang, e):
    paths = all_paths_for("exp", e["slug"])
    path = paths[lang]
    crumbs = [(L(UI["home"], lang), page_path("inicio", lang)), (L(PAGES["trayectoria"]["title"], lang), page_path("trayectoria", lang))]
    meta = [("pin", E(L(e["place"], lang))), ("cal", E(fmt_range(e["start"], e["end"], lang))), ("clock", E(fmt_duration(e["start"], e["end"], lang)))]
    hero_html = hero(lang, path, L(e["role"], lang), f'<b>{E(L(e["org"], lang))}</b>. {E(L(e["summary"], lang))}', "ficha", crumbs,
                     L(UI["kind_exp"], lang), meta, links_list(e.get("links"), lang))
    info = facts([(L(UI["role"], lang), E(L(e["role"], lang))), (L(UI["org"], lang), E(L(e["org"], lang))),
                  (L(UI["place"], lang), E(L(e["place"], lang))), (L(UI["mode"], lang), E(L(e["mode"], lang))),
                  (L(UI["dates"], lang), E(fmt_range(e["start"], e["end"], lang))), (L(UI["duration"], lang), E(fmt_duration(e["start"], e["end"], lang)))])
    main = exp_body(e, path, lang, 2)
    if e.get("projects"):
        main += f"<h2>{E(L(UI['related_projects'], lang))}</h2>" + '<div class="grid c2">' + "".join(card_proj(PROJ[s_], path, lang) for s_ in e["projects"] if s_ in PROJ) + "</div>"
    main += pager("exp", e["slug"], path, lang)
    aside = box(L(PTYPES["ficha"], lang), info) + siblings_box("exp", e["slug"], path, lang)
    write_page(lang, path, paths, L(e["role"], lang), L(e["summary"], lang), "ficha", detail_layout(main, aside), "trayectoria", "exp", hero_html=hero_html)


# ------------------------------------------------------------------ formación
def edu_body(f, lang, level=3):
    h = f"h{level}"
    out = ""
    for sec in f.get("sections", []):
        out += f"<{h}>{E(L(sec['title'], lang))}</{h}>" + ul(sec.get("items"), lang)
    if f.get("credentials"):
        out += f"<{h}>{E(L(UI['credential'], lang))}</{h}>" + facts([(L(a, lang), f"<code>{E(b)}</code>") for a, b in f["credentials"]])
    return out


def build_formacion(lang):
    key = "formacion"
    paths = all_paths_for(None, key=key)
    path = paths[lang]
    hero_html = hero(lang, path, L(PAGES[key]["title"], lang), E(L(PAGES[key]["desc"], lang)), "panorama")
    items = sorted(FORMACION, key=sort_key, reverse=True)
    rows = "".join(
        f'<tr><td><a href="{rel(path, detail_path("edu", f["slug"], lang))}">{E(L(f["program"], lang))}</a></td><td>{E(L(f["inst"], lang))}</td>'
        f'<td>{E(fmt_range(f["start"], f["end"], lang))}</td><td>{E(L(f["status"], lang))}</td></tr>' for f in items)
    content = block("resumen", 0, {"es": "Todos los estudios", "en": "All studies", "fr": "Toutes les formations"}[lang],
                    f'<div class="table-wrap"><table><thead><tr><th>{E(L(UI["program"], lang))}</th><th>{E(L(UI["institution"], lang))}</th>'
                    f'<th>{E(L(UI["dates"], lang))}</th><th>{E(L(UI["status"], lang))}</th></tr></thead><tbody>{rows}</tbody></table></div>')
    entries = [("resumen", {"es": "Todos los estudios", "en": "All studies", "fr": "Toutes les formations"}[lang])]
    for gi, (area, label) in enumerate([("tec", UI["technology"]), ("hum", UI["humanities"])], start=1):
        scope = f"g-{area}"
        accs = ""
        for f in [x for x in items if x["area"] == area]:
            sub = f'{E(L(f["inst"], lang))} · {E(fmt_range(f["start"], f["end"], lang))}'
            inner = f"<p><b>{E(L(f['summary'], lang))}</b></p>" + facts([(L(UI["status"], lang), E(L(f["status"], lang))), (L(UI["place"], lang), E(L(f["place"], lang)))]) + \
                edu_body(f, lang, 4) + f'<div class="actions"><a class="btn small" href="{rel(path, detail_path("edu", f["slug"], lang))}">{E(L(UI["see_detail"], lang))} {icon("arrow")}</a></div>'
            accs += acc(E(L(f["program"], lang)), sub, inner, open_=(f["slug"] == "filosofia"), id_=f["slug"])
        content += block(scope, gi, L(label, lang), acc_tools(scope, lang) + accs)
        entries.append((scope, L(label, lang)))
    # Lecturas
    lect = EDU["filosofia"]["sections"][3]
    content += block("lecturas", 3, L(lect["title"], lang), f'<div class="lectio">{ul(lect["items"], lang)}</div>')
    entries.append(("lecturas", L(lect["title"], lang)))
    write_page(lang, path, paths, L(PAGES[key]["title"], lang), L(PAGES[key]["desc"], lang), "panorama",
               with_toc(entries, content, lang), key, hero_html=hero_html)


def build_edu_detail(lang, f):
    paths = all_paths_for("edu", f["slug"])
    path = paths[lang]
    crumbs = [(L(UI["home"], lang), page_path("inicio", lang)), (L(PAGES["formacion"]["title"], lang), page_path("formacion", lang))]
    meta = [("cap", E(L(f["inst"], lang))), ("pin", E(L(f["place"], lang))), ("cal", E(fmt_range(f["start"], f["end"], lang)))]
    hero_html = hero(lang, path, L(f["program"], lang), E(L(f["summary"], lang)), "ficha", crumbs, L(UI["kind_edu"], lang), meta)
    info = facts([(L(UI["program"], lang), E(L(f["program"], lang))), (L(UI["institution"], lang), E(L(f["inst"], lang))),
                  (L(UI["place"], lang), E(L(f["place"], lang))), (L(UI["dates"], lang), E(fmt_range(f["start"], f["end"], lang))),
                  (L(UI["status"], lang), E(L(f["status"], lang)))])
    main = edu_body(f, lang, 2)
    rel_proj = [p for p in PROYECTOS if p.get("edu") == f["slug"]]
    if rel_proj:
        main += f"<h2>{E(L(UI['related_projects'], lang))}</h2>" + '<div class="grid c2">' + "".join(card_proj(p, path, lang) for p in rel_proj) + "</div>"
    main += pager("edu", f["slug"], path, lang)
    aside = box(L(PTYPES["ficha"], lang), info) + siblings_box("edu", f["slug"], path, lang)
    write_page(lang, path, paths, L(f["program"], lang), L(f["summary"], lang), "ficha", detail_layout(main, aside), "formacion", "edu", hero_html=hero_html)


# ------------------------------------------------------------------ proyectos
def build_proyectos(lang):
    key = "proyectos"
    paths = all_paths_for(None, key=key)
    path = paths[lang]
    hero_html = hero(lang, path, L(PAGES[key]["title"], lang), E(L(PAGES[key]["desc"], lang)), "panorama")
    chips = f'<button class="chip" type="button" data-filter="*" aria-pressed="true">{E(L(UI["all"], lang))}</button>'
    for c in CATS:
        chips += f'<button class="chip" type="button" data-filter="{c}" aria-pressed="false">{E(L(CATS[c], lang))}</button>'
    techs = ["Django", "JavaScript", "PostgreSQL", "Supabase", "Docker", "Python", "Flask", "C"]
    chips2 = "".join(f'<button class="chip" type="button" data-filter="{E(x)}" aria-pressed="false">{E(x)}</button>' for x in techs)
    flt = (f'<div class="filters"><label class="search">{icon("search")}<span class="visually-hidden">{E(L(UI["filter_text"], lang))}</span>'
           f'<input type="search" placeholder="{E(L(UI["filter_text"], lang))}…"></label><div class="chips">{chips}</div><div class="chips">{chips2}</div>'
           f'<span class="count" data-count></span></div>')
    cards = "".join(card_proj(p, path, lang, filterable=True) for p in PROYECTOS)
    lst = f'<div class="grid c2" data-filter-list>{cards}</div><p class="empty" data-empty hidden>{E(L(UI["no_results"], lang))}</p>'
    body = f'<div class="wrap section" data-filter-scope>{flt}{lst}</div>'
    # Tabla completa
    rows = "".join(
        f'<tr><td><a href="{rel(path, detail_path("proj", p["slug"], lang))}">{E(L(p["name"], lang))}</a></td><td>{E(L(CATS[p["cat"]], lang))}</td>'
        f'<td>{E(L(STATUS[p["status"]], lang))}</td><td>{E(fmt_range(p.get("start"), p.get("end"), lang))}</td><td>{E(", ".join(p["stack"]))}</td></tr>' for p in PROYECTOS)
    body += section("tabla", "", E({"es": "Todos los proyectos en una tabla", "en": "All projects in one table", "fr": "Tous les projets dans un tableau"}[lang]), "",
                    f'<div class="table-wrap"><table><thead><tr><th>{E({"es": "Proyecto", "en": "Project", "fr": "Projet"}[lang])}</th><th>{E({"es": "Tipo", "en": "Type", "fr": "Type"}[lang])}</th>'
                    f'<th>{E(L(UI["status"], lang))}</th><th>{E(L(UI["dates"], lang))}</th><th>{E(L(UI["stack"], lang))}</th></tr></thead><tbody>{rows}</tbody></table></div>', "tint")
    write_page(lang, path, paths, L(PAGES[key]["title"], lang), L(PAGES[key]["desc"], lang), "panorama", body, key, hero_html=hero_html)


def build_proj_detail(lang, p):
    paths = all_paths_for("proj", p["slug"])
    path = paths[lang]
    crumbs = [(L(UI["home"], lang), page_path("inicio", lang)), (L(PAGES["proyectos"]["title"], lang), page_path("proyectos", lang))]
    meta = [("data", E(L(CATS[p["cat"]], lang))), ("cal", E(fmt_range(p.get("start"), p.get("end"), lang))), ("info", E(L(STATUS[p["status"]], lang)))]
    hero_html = hero(lang, path, L(p["name"], lang), E(L(p["summary"], lang)), "ficha", crumbs, L(UI["kind_proj"], lang), meta, links_list(p.get("links"), lang))
    main = ""
    if p.get("private"):
        main += note(E(L(UI["private"], lang)))
    if p.get("figures"):
        main += stats(p["figures"], lang) + '<div style="height:1.4rem"></div>'
    if p.get("context"):
        main += f"<h2>{E(L(UI['context'], lang))}</h2><p>{E(L(p['context'], lang))}</p>"
    for sec in p.get("sections", []):
        main += f"<h2>{E(L(sec['title'], lang))}</h2>" + ul(sec["items"], lang)
    if p.get("note"):
        main += note(E(L(p["note"], lang)), "brand")
    rel_html = ""
    if p.get("exp") and p["exp"] in EXP:
        rel_html += card_exp(EXP[p["exp"]], path, lang)
    if p.get("edu") and p["edu"] in EDU:
        rel_html += card_edu(EDU[p["edu"]], path, lang)
    if rel_html:
        main += f"<h2>{E(L(UI['related'], lang))}</h2><div class=\"grid c2\">{rel_html}</div>"
    main += pager("proj", p["slug"], path, lang)
    links = "".join(f'<li><a href="{E(u)}" rel="noopener">{E(L(lbl, lang))} ↗</a></li>' for lbl, u in p.get("links", []))
    info = facts([({"es": "Tipo", "en": "Type", "fr": "Type"}[lang], E(L(CATS[p["cat"]], lang))), (L(UI["status"], lang), E(L(STATUS[p["status"]], lang))),
                  (L(UI["dates"], lang), E(fmt_range(p.get("start"), p.get("end"), lang)))])
    aside = box(L(PTYPES["ficha"], lang), info + f'<div class="chips" style="gap:.35rem;margin-top:.6rem">{tags(p["stack"])}</div>')
    if links:
        aside += box(L(UI["links"], lang), f"<ul>{links}</ul>")
    aside += siblings_box("proj", p["slug"], path, lang)
    write_page(lang, path, paths, L(p["name"], lang), L(p["summary"], lang), "ficha", detail_layout(main, aside), "proyectos", "proj", hero_html=hero_html)


# ------------------------------------------------------------------ habilidades
def skill_body(s, frm, lang, level=3):
    h = f"h{level}"
    out = ""
    for g in s["groups"]:
        out += f"<{h}>{E(L(g['title'], lang))}</{h}>" + ul(g["items"], lang)
    if s.get("ev"):
        out += f"<{h}>{E(L(UI['where_used'], lang))}</{h}>" + evidence_links(s["ev"], frm, lang)
    return out


def build_habilidades(lang):
    key = "habilidades"
    paths = all_paths_for(None, key=key)
    path = paths[lang]
    hero_html = hero(lang, path, L(PAGES[key]["title"], lang), E(L(PAGES[key]["desc"], lang)), "panorama")
    entries, content = [], ""
    for gi, (area, label) in enumerate([("tec", UI["technology"]), ("doc", UI["teaching"])]):
        scope = f"g-{area}"
        accs = ""
        for s in [x for x in HABILIDADES if x["area"] == area]:
            inner = f"<p>{E(L(s['intro'], lang))}</p>" + skill_body(s, path, lang, 4) + \
                f'<div class="actions"><a class="btn small" href="{rel(path, detail_path("skill", s["slug"], lang))}">{E(L(UI["see_detail"], lang))} {icon("arrow")}</a></div>'
            n = sum(len(g["items"]) for g in s["groups"])
            accs += acc(E(L(s["title"], lang)), f"{n} · {E(L(s['intro'], lang))}", inner, id_=s["slug"])
        content += block(scope, gi, L(label, lang), acc_tools(scope, lang) + accs)
        entries.append((scope, L(label, lang)))
    flt = (f'<div class="filters"><label class="search">{icon("search")}<span class="visually-hidden">{E(L(UI["filter_text"], lang))}</span>'
           f'<input type="search" placeholder="{E(L(UI["filter_text"], lang))}…"></label><span class="count" data-count></span></div>')
    flat = ""
    for s in HABILIDADES:
        for g in s["groups"]:
            for it in g["items"]:
                flat += (f'<div class="result" data-item data-tags="{s["area"]}"><em>{E(L(s["title"], lang))} · {E(L(g["title"], lang))}</em>'
                         f'<span>{E(L(it, lang))}</span></div>')
    content += block("todas", 2, {"es": "Todas las habilidades, en una lista filtrable", "en": "Every skill, in a filterable list", "fr": "Toutes les compétences, dans une liste filtrable"}[lang],
                     f'<div data-filter-scope>{flt}<div class="results" data-filter-list>{flat}</div><p class="empty" data-empty hidden>{E(L(UI["no_results"], lang))}</p></div>')
    entries.append(("todas", {"es": "Lista filtrable", "en": "Filterable list", "fr": "Liste filtrable"}[lang]))
    write_page(lang, path, paths, L(PAGES[key]["title"], lang), L(PAGES[key]["desc"], lang), "panorama",
               with_toc(entries, content, lang), key, hero_html=hero_html)


def build_skill_detail(lang, s):
    paths = all_paths_for("skill", s["slug"])
    path = paths[lang]
    crumbs = [(L(UI["home"], lang), page_path("inicio", lang)), (L(PAGES["habilidades"]["title"], lang), page_path("habilidades", lang))]
    hero_html = hero(lang, path, L(s["title"], lang), E(L(s["intro"], lang)), "ficha", crumbs, L(UI["kind_skill"], lang))
    main = skill_body(s, path, lang, 2) + pager("skill", s["slug"], path, lang)
    n = sum(len(g["items"]) for g in s["groups"])
    info = facts([({"es": "Elementos", "en": "Items", "fr": "Éléments"}[lang], str(n)),
                  ({"es": "Área", "en": "Area", "fr": "Domaine"}[lang], E(L(UI["teaching"] if s["area"] == "doc" else UI["technology"], lang)))])
    aside = box(L(PTYPES["ficha"], lang), info) + siblings_box("skill", s["slug"], path, lang)
    write_page(lang, path, paths, L(s["title"], lang), L(s["intro"], lang), "ficha", detail_layout(main, aside), "habilidades", "skill", hero_html=hero_html)


# ------------------------------------------------------------------ idiomas
def build_idiomas(lang):
    key = "idiomas"
    paths = all_paths_for(None, key=key)
    path = paths[lang]
    hero_html = hero(lang, path, L(PAGES[key]["title"], lang), E(L(PAGES[key]["desc"], lang)), "panorama")
    heads = [UI["listening"], UI["speaking"], UI["reading"], UI["writing"]]
    rows = ""
    for i in IDIOMAS:
        cells = "".join(f"<td>{E(L(x, lang)) if x else '—'}</td>" for x in i["skills"])
        rows += f'<tr><td><a href="{rel(path, detail_path("lang", i["slug"], lang))}">{E(L(i["name"], lang))}</a></td><td>{E(L(i["level"], lang))}</td>{cells}</tr>'
    table = (f'<div class="table-wrap"><table><thead><tr><th>{E(L(UI["kind_lang"], lang))}</th><th>{E(L(UI["level"], lang))}</th>'
             + "".join(f"<th>{E(L(h, lang))}</th>" for h in heads) + f"</tr></thead><tbody>{rows}</tbody></table></div>")
    panels = []
    for i in IDIOMAS:
        panel = (f'<p class="lead" style="font-size:1.1rem"><b>{E(L(i["level"], lang))}</b></p><h3>{E(L(UI["evidence"], lang))}</h3>' + ul(i["evidence"], lang) +
                 f'<div class="actions"><a class="btn small" href="{rel(path, detail_path("lang", i["slug"], lang))}">{E(L(UI["see_detail"], lang))} {icon("arrow")}</a></div>')
        panels.append((L(i["name"], lang), panel))
    content = block("tabla", 0, {"es": "Nivel por destreza", "en": "Level by skill", "fr": "Niveau par compétence"}[lang], table)
    content += block("detalle", 1, {"es": "Cada idioma, con sus pruebas", "en": "Each language, with its evidence", "fr": "Chaque langue, avec ses preuves"}[lang], tabs("tabs-idiomas", panels))
    entries = [("tabla", {"es": "Nivel por destreza", "en": "Level by skill", "fr": "Niveau par compétence"}[lang]),
               ("detalle", {"es": "Cada idioma", "en": "Each language", "fr": "Chaque langue"}[lang])]
    write_page(lang, path, paths, L(PAGES[key]["title"], lang), L(PAGES[key]["desc"], lang), "panorama",
               with_toc(entries, content, lang), key, hero_html=hero_html)


def build_lang_detail(lang, i):
    paths = all_paths_for("lang", i["slug"])
    path = paths[lang]
    crumbs = [(L(UI["home"], lang), page_path("inicio", lang)), (L(PAGES["idiomas"]["title"], lang), page_path("idiomas", lang))]
    hero_html = hero(lang, path, L(i["name"], lang), f'<span lang="{i["code"]}">{E(i["native"])}</span> · {E(L(i["level"], lang))}', "ficha", crumbs, L(UI["kind_lang"], lang))
    heads = [UI["listening"], UI["speaking"], UI["reading"], UI["writing"]]
    main = f"<h2>{E(L(UI['evidence'], lang))}</h2>" + ul(i["evidence"], lang) + pager("lang", i["slug"], path, lang)
    info = facts([(L(UI["level"], lang), E(L(i["level"], lang)))] + [(L(h, lang), E(L(x, lang)) if x else "—") for h, x in zip(heads, i["skills"])])
    aside = box(L(PTYPES["ficha"], lang), info) + siblings_box("lang", i["slug"], path, lang)
    write_page(lang, path, paths, L(i["name"], lang), f'{L(i["name"], lang)}: {L(i["level"], lang)}', "ficha", detail_layout(main, aside), "idiomas", "lang", hero_html=hero_html)


# ------------------------------------------------------------------ cronología
def build_cronologia(lang):
    key = "cronologia"
    paths = all_paths_for(None, key=key)
    path = paths[lang]
    hero_html = hero(lang, path, L(PAGES[key]["title"], lang), E(L(PAGES[key]["desc"], lang)), "panorama")
    areas = {"doc": UI["teaching"], "tec": UI["technology"], "hum": UI["humanities"], "edu": UI["education"]}
    chips = f'<button class="chip" type="button" data-filter="*" aria-pressed="true">{E(L(UI["all"], lang))}</button>' + "".join(
        f'<button class="chip" type="button" data-filter="{a}" aria-pressed="false">{E(L(v, lang))}</button>' for a, v in areas.items())
    events = sorted(CRONOLOGIA, key=lambda x: x[0], reverse=True)
    lis, year = "", None
    for d, area, title, txt, link in events:
        y = d[:4]
        if y != year:
            lis += f'<li class="year" data-item data-tags="{"|".join(areas)}">{y}</li>'
            year = y
        cls = {"doc": "hum", "hum": "hum", "edu": "edu"}.get(area, "")
        tt = E(L(title, lang))
        if link:
            tt = f'<a href="{rel(path, detail_path(link[0], link[1], lang))}">{tt}</a>'
        why = f'<p class="why">{E(L(txt, lang))}</p>' if txt else ""
        lis += f'<li class="{cls}" data-item data-tags="{area}"><div class="when">{E(fmt_date(d, lang))} · {E(L(areas[area], lang))}</div><div class="what">{tt}</div>{why}</li>'
    body = (f'<div class="wrap section" data-filter-scope><div class="filters"><div class="chips">{chips}</div><span class="count" data-count></span></div>'
            f'<ol class="timeline" data-filter-list>{lis}</ol></div>')
    write_page(lang, path, paths, L(PAGES[key]["title"], lang), L(PAGES[key]["desc"], lang), "panorama", body, key, hero_html=hero_html)


# ------------------------------------------------------------------ ficha de datos
def build_ficha(lang):
    key = "ficha"
    paths = all_paths_for(None, key=key)
    path = paths[lang]
    hero_html = hero(lang, path, L(PAGES[key]["title"], lang), E(L(PAGES[key]["desc"], lang)), "panorama",
                     actions=f'<div class="actions"><a class="btn" href="{rel(path, "datos/perfil.json")}">{icon("data")}{E(L(UI["json"], lang))}</a>'
                             f'<button class="btn" type="button" onclick="window.print()">{icon("print")}{E(L(UI["print"], lang))}</button></div>')
    w = {"es": ["Identidad y contacto", "Puestos", "Estudios y credenciales", "Proyectos y enlaces", "Cifras con su fuente", "Idiomas"],
         "en": ["Identity and contact", "Jobs", "Studies and credentials", "Projects and links", "Figures with their source", "Languages"],
         "fr": ["Identité et contact", "Postes", "Études et identifiants", "Projets et liens", "Chiffres et sources", "Langues"]}[lang]
    ident = facts([
        ({"es": "Nombre completo", "en": "Full name", "fr": "Nom complet"}[lang], E(PERSONA["nombre_completo"])),
        ({"es": "Titular", "en": "Headline", "fr": "Titre"}[lang], E(L(PERSONA["titular"], lang))),
        ({"es": "Ciudad", "en": "City", "fr": "Ville"}[lang], E(L(PERSONA["ciudad"], lang))),
        ({"es": "Nacionalidad", "en": "Citizenship", "fr": "Nationalité"}[lang], E(L(PERSONA["nacionalidad"], lang))),
        (L(UI["email"], lang), f'<a href="mailto:{PERSONA["correo"]}">{E(PERSONA["correo"])}</a>'),
        ("WhatsApp", f'<a href="{PERSONA["whatsapp_url"]}">{E(PERSONA["whatsapp"])}</a>'),
        ("LinkedIn", f'<a href="{PERSONA["linkedin"]}">{E(PERSONA["linkedin"])}</a>'),
        ("GitHub", f'<a href="{PERSONA["github"]}">{E(PERSONA["github"])}</a>'),
        ({"es": "Sitio web", "en": "Website", "fr": "Site web"}[lang], f'<a href="{PERSONA["web"]}">{E(PERSONA["web"])}</a>'),
    ])
    jobs = "".join(f'<tr><td><a href="{rel(path, detail_path("exp", e["slug"], lang))}">{E(L(e["role"], lang))}</a></td><td>{E(L(e["org"], lang))}</td>'
                   f'<td>{E(L(e["place"], lang))}</td><td>{E(L(e["mode"], lang))}</td><td>{E(e["start"] or "")}</td><td>{E(e["end"] or L(UI["present"], lang))}</td></tr>'
                   for e in sorted(EXPERIENCIA, key=sort_key, reverse=True))
    jobs = (f'<div class="table-wrap"><table><thead><tr><th>{E(L(UI["role"], lang))}</th><th>{E(L(UI["org"], lang))}</th><th>{E(L(UI["place"], lang))}</th>'
            f'<th>{E(L(UI["mode"], lang))}</th><th>{E({"es": "Inicio", "en": "Start", "fr": "Début"}[lang])}</th><th>{E({"es": "Fin", "en": "End", "fr": "Fin"}[lang])}</th></tr></thead><tbody>{jobs}</tbody></table></div>')
    studies = "".join(f'<tr><td><a href="{rel(path, detail_path("edu", f["slug"], lang))}">{E(L(f["program"], lang))}</a></td><td>{E(L(f["inst"], lang))}</td>'
                      f'<td>{E(f["start"])}</td><td>{E(f["end"])}</td><td>{E(L(f["status"], lang))}</td></tr>' for f in sorted(FORMACION, key=sort_key, reverse=True))
    creds = "".join(f'<tr><td>{E(L(a, lang))}</td><td><code>{E(b)}</code></td></tr>' for f in FORMACION for a, b in f.get("credentials", []))
    studies = (f'<div class="table-wrap"><table><thead><tr><th>{E(L(UI["program"], lang))}</th><th>{E(L(UI["institution"], lang))}</th>'
               f'<th>{E({"es": "Inicio", "en": "Start", "fr": "Début"}[lang])}</th><th>{E({"es": "Fin", "en": "End", "fr": "Fin"}[lang])}</th><th>{E(L(UI["status"], lang))}</th></tr></thead><tbody>{studies}</tbody></table></div>'
               f'<div class="table-wrap"><table><thead><tr><th>{E(L(UI["credential"], lang))}</th><th>ID</th></tr></thead><tbody>{creds}</tbody></table></div>')
    plinks = ""
    for p in PROYECTOS:
        lk = " · ".join(f'<a href="{E(u)}">{E(L(lbl, lang))}</a>' for lbl, u in p.get("links", [])) or (E(L(UI["private"], lang)) if p.get("private") else "—")
        plinks += f'<tr><td><a href="{rel(path, detail_path("proj", p["slug"], lang))}">{E(L(p["name"], lang))}</a></td><td>{E(L(STATUS[p["status"]], lang))}</td><td>{lk}</td></tr>'
    plinks = (f'<div class="table-wrap"><table><thead><tr><th>{E({"es": "Proyecto", "en": "Project", "fr": "Projet"}[lang])}</th><th>{E(L(UI["status"], lang))}</th>'
              f'<th>{E(L(UI["links"], lang))}</th></tr></thead><tbody>{plinks}</tbody></table></div>')
    figs = "".join(f"<tr><td><b>{E(v)}</b></td><td>{E(L(lbl, lang))}</td><td>{E(L(src, lang))}</td></tr>" for v, lbl, src in CIFRAS)
    figs = (f'<div class="table-wrap"><table><thead><tr><th>{E(L(UI["figure"], lang))}</th><th>{E(L(UI["what"], lang))}</th><th>{E(L(UI["source"], lang))}</th></tr></thead>'
            f'<tbody>{figs}</tbody></table></div>')
    langs = "".join(f'<tr><td>{E(L(i["name"], lang))}</td><td>{E(L(i["level"], lang))}</td></tr>' for i in IDIOMAS)
    langs = f'<div class="table-wrap"><table><thead><tr><th>{E(L(UI["kind_lang"], lang))}</th><th>{E(L(UI["level"], lang))}</th></tr></thead><tbody>{langs}</tbody></table></div>'
    parts = [ident, jobs, studies, plinks, figs, langs]
    ids = ["identidad", "puestos", "estudios", "proyectos", "cifras", "idiomas"]
    content = "".join(block(ids[i], i, w[i], parts[i]) for i in range(len(parts)))
    write_page(lang, path, paths, L(PAGES[key]["title"], lang), L(PAGES[key]["desc"], lang), "panorama",
               with_toc(list(zip(ids, w)), content, lang), key, hero_html=hero_html)


# ------------------------------------------------------------------ servicios
def build_servicios(lang):
    key = "servicios"
    paths = all_paths_for(None, key=key)
    path = paths[lang]
    hero_html = hero(lang, path, L(PAGES[key]["title"], lang), E(L(PAGES[key]["desc"], lang)), "resumen")
    cards = "".join(f'<article class="card facet{" hum" if i == 2 else ""}"><div class="ico">{icon(["code", "globe", "lyre"][i])}</div><h3>{E(L(s["title"], lang))}</h3>'
                    f'<p>{E(L(s["text"], lang))}</p>{ul(s["items"], lang)}'
                    f'<a class="go" href="{rel(path, page_path("contacto", lang))}">{E(L(UI["write_me"], lang))} {icon("arrow")}</a></article>' for i, s in enumerate(SERVICIOS))
    body = section("servicios", "I", E({"es": "En qué puedo ayudarte", "en": "How I can help", "fr": "Comment je peux vous aider"}[lang]), "", f'<div class="grid c3">{cards}</div>')
    faqs = "".join(acc(E(L(q, lang)), "", f"<p>{E(L(a, lang))}</p>", id_=f"faq-{n}") for n, (q, a) in enumerate(FAQ, start=1))
    body += section("faq", "II", E({"es": "Preguntas frecuentes", "en": "Frequently asked questions", "fr": "Questions fréquentes"}[lang]), "", f'<div class="prose" style="max-width:52rem">{faqs}</div>', "tint")
    write_page(lang, path, paths, L(PAGES[key]["title"], lang), L(PAGES[key]["desc"], lang), "resumen", body, key, hero_html=hero_html)


# ------------------------------------------------------------------ CV
def build_cv(lang):
    key = "cv"
    paths = all_paths_for(None, key=key)
    path = paths[lang]
    hero_html = hero(lang, path, L(PAGES[key]["title"], lang), E(L(PAGES[key]["desc"], lang)), "resumen",
                     actions=f'<div class="actions"><button class="btn" type="button" onclick="window.print()">{icon("print")}{E(L(UI["print"], lang))}</button></div>')

    def cv_panel(area):
        roles = [e for e in sorted(EXPERIENCIA, key=sort_key, reverse=True)]
        main = [e for e in roles if e["area"] == area]
        other = [e for e in roles if e["area"] != area]
        out = f"<p class=\"lead\" style=\"font-size:1.05rem\">{E(L(DOCENCIA['lead'] if area == 'doc' else TECNOLOGIA['lead'], lang))}</p>"
        out += f"<h3>{E({'es': 'Experiencia', 'en': 'Experience', 'fr': 'Expérience'}[lang])}</h3>"
        for e in main:
            out += f"<h4>{E(L(e['role'], lang))} · {E(L(e['org'], lang))}</h4><p><small>{E(fmt_range(e['start'], e['end'], lang))} · {E(L(e['place'], lang))}</small></p><p>{E(L(e['summary'], lang))}</p>"
        out += f"<h3>{E({'es': 'Otra experiencia', 'en': 'Other experience', 'fr': 'Autres expériences'}[lang])}</h3><ul>" + "".join(
            f"<li>{E(L(e['role'], lang))} · {E(L(e['org'], lang))} ({E(fmt_range(e['start'], e['end'], lang))})</li>" for e in other) + "</ul>"
        out += f"<h3>{E(L(PAGES['formacion']['title'], lang))}</h3><ul>" + "".join(
            f"<li><b>{E(L(f['program'], lang))}</b> · {E(L(f['inst'], lang))} ({E(fmt_range(f['start'], f['end'], lang))})</li>"
            for f in sorted(FORMACION, key=sort_key, reverse=True)) + "</ul>"
        out += f"<h3>{E(L(PAGES['idiomas']['title'], lang))}</h3><p>" + " · ".join(f"{E(L(i['name'], lang))}: {E(L(i['level'], lang))}" for i in IDIOMAS) + "</p>"
        sk = [s for s in HABILIDADES if s["area"] == area] + [s for s in HABILIDADES if s["area"] != area][:2]
        out += f"<h3>{E(L(PAGES['habilidades']['title'], lang))}</h3><ul>" + "".join(f"<li><b>{E(L(s['title'], lang))}:</b> {E(L(s['intro'], lang))}</li>" for s in sk) + "</ul>"
        return out
    body = (f'<div class="wrap section"><div class="prose" style="max-width:56rem">'
            + tabs("tabs-cv", [(L(UI["teaching"], lang), cv_panel("doc")), (L(UI["technology"], lang), cv_panel("tec"))])
            + note(E({"es": "¿Necesitas el CV en Word o PDF? Escríbeme y te lo envío en español, inglés o francés.",
                      "en": "Need the résumé as a Word or PDF file? Write to me and I will send it in Spanish, English or French.",
                      "fr": "Besoin du CV en Word ou en PDF ? Écrivez-moi et je vous l’envoie en espagnol, en anglais ou en français."}[lang]), "brand")
            + "</div></div>")
    write_page(lang, path, paths, L(PAGES[key]["title"], lang), L(PAGES[key]["desc"], lang), "resumen", body, key, hero_html=hero_html)


# ------------------------------------------------------------------ contacto
def build_contacto(lang):
    key = "contacto"
    paths = all_paths_for(None, key=key)
    path = paths[lang]
    hero_html = hero(lang, path, L(PAGES[key]["title"], lang),
                     E({"es": "Escríbeme por el medio que prefieras, en español, inglés o francés.",
                        "en": "Write to me however you prefer, in Spanish, English or French.",
                        "fr": "Écrivez-moi par le moyen de votre choix, en espagnol, en anglais ou en français."}[lang]), "resumen")
    c = PERSONA
    cards = (f'<article class="card facet"><div class="ico">{icon("mail")}</div><h3>{E(L(UI["email"], lang))}</h3><p><a href="mailto:{c["correo"]}">{E(c["correo"])}</a></p>'
             f'<div class="foot"><button class="btn small" type="button" data-copy="{c["correo"]}">{E(L(UI["copy"], lang))}</button></div></article>'
             f'<article class="card facet"><div class="ico">{icon("chat")}</div><h3>WhatsApp</h3><p><a href="{c["whatsapp_url"]}" rel="noopener">{E(c["whatsapp"])}</a></p></article>'
             f'<article class="card facet"><div class="ico">{icon("in")}</div><h3>LinkedIn</h3><p><a href="{c["linkedin"]}" rel="noopener">/in/gabrielambrosini</a></p></article>'
             f'<article class="card facet"><div class="ico">{icon("gh")}</div><h3>GitHub</h3><p><a href="{c["github"]}" rel="noopener">@gabriel-1607</a></p></article>')
    body = section("medios", "", E({"es": "Medios de contacto", "en": "Ways to reach me", "fr": "Moyens de contact"}[lang]),
                   E(L(c["ciudad"], lang)) + " · " + E({"es": "Zona horaria de Ecuador (UTC−5)", "en": "Ecuador time zone (UTC−5)", "fr": "Fuseau horaire de l’Équateur (UTC−5)"}[lang]),
                   f'<div class="grid c4">{cards}</div>')
    write_page(lang, path, paths, L(PAGES[key]["title"], lang), L(PAGES[key]["desc"], lang), "resumen", body, key, hero_html=hero_html)


# ------------------------------------------------------------------ buscar y mapa
def build_buscar(lang):
    key = "buscar"
    paths = all_paths_for(None, key=key)
    path = paths[lang]
    hero_html = hero(lang, path, L(PAGES[key]["title"], lang), E(L(PAGES[key]["desc"], lang)), "resumen")
    body = (f'<div class="wrap section"><div class="prose" style="max-width:52rem"><div id="buscador" data-index="{rel(path, f"datos/indice-{lang}.json")}">'
            f'<label class="search">{icon("search")}<span class="visually-hidden">{E(L(UI["search"], lang))}</span>'
            f'<input type="search" autofocus placeholder="{E(L(UI["search_ph"], lang))}"></label></div>'
            f'<p class="count" id="resultados-info" style="margin:1rem 0" aria-live="polite"></p><div class="results" id="resultados"></div>'
            f'<noscript><p>{E({"es": "El buscador necesita JavaScript. Usa el mapa del sitio o la ficha de datos.", "en": "Search needs JavaScript. Use the site map or the fact sheet.", "fr": "La recherche nécessite JavaScript. Utilisez le plan du site ou la fiche de données."}[lang])}</p></noscript>'
            f'</div></div>')
    write_page(lang, path, paths, L(PAGES[key]["title"], lang), L(PAGES[key]["desc"], lang), "resumen", body, key, hero_html=hero_html)


def build_mapa(lang, inventory):
    key = "mapa"
    paths = all_paths_for(None, key=key)
    path = paths[lang]
    hero_html = hero(lang, path, L(PAGES[key]["title"], lang), E(L(PAGES[key]["desc"], lang)), "resumen")
    content = ""
    entries = []
    for i, pt in enumerate(("resumen", "panorama", "ficha")):
        items = [x for x in inventory if x["ptype"] == pt and x["lang"] == lang and x["path"] != path]
        lis = "".join(f'<li><a href="{rel(path, x["path"])}">{E(x["title"])}</a> <small style="color:var(--ink-3)">— {E(x["desc"][:140])}</small></li>' for x in items)
        content += block(f"t-{pt}", i, L(PTYPES[pt], lang), f"<p>{E(L(PTYPE_HELP[pt], lang))}</p><ul>{lis}</ul>")
        entries.append((f"t-{pt}", L(PTYPES[pt], lang)))
    write_page(lang, path, paths, L(PAGES[key]["title"], lang), L(PAGES[key]["desc"], lang), "resumen",
               with_toc(entries, content, lang), key, hero_html=hero_html)


# =========================================================================== extras
def build_extras():
    # Índices de búsqueda
    os.makedirs(os.path.join(OUT, "datos"), exist_ok=True)
    kinds = {"page": "kind_page", "exp": "kind_exp", "edu": "kind_edu", "proj": "kind_proj", "skill": "kind_skill", "lang": "kind_lang"}
    for lang in LANGS:
        sp = page_path("buscar", lang)
        idx = [{"t": p["title"], "u": rel(sp, p["path"]), "k": f'{L(PTYPES[p["ptype"]], lang)} · {L(UI[kinds[p["kind"]]], lang)}',
                "x": (p["desc"] + " " + p["text"])[:7000]} for p in PAGES_BUILT if p["lang"] == lang and p["path"] != sp]
        fn = os.path.join(OUT, "datos", f"indice-{lang}.json")
        with open(fn, "w", encoding="utf-8") as fh:
            json.dump(idx, fh, ensure_ascii=False, separators=(",", ":"))
        GENERATED.add(os.path.relpath(fn, OUT))
    # Datos completos
    perfil = {
        "_descripcion": "Datos completos de Gabriel Ambrosini Cabrera. Fuente de verdad del sitio gabriel-1607.github.io. Textos en es, en y fr.",
        "actualizado": UPDATED, "persona": PERSONA, "trayectoria": EXPERIENCIA, "formacion": FORMACION, "proyectos": PROYECTOS,
        "habilidades": HABILIDADES, "idiomas": IDIOMAS, "servicios": SERVICIOS, "faq": FAQ, "cronologia": CRONOLOGIA, "cifras": CIFRAS,
        "paginas": [{"lang": p["lang"], "url": BASE_URL + p["path"], "titulo": p["title"], "tipo": p["ptype"]} for p in PAGES_BUILT],
    }
    fn = os.path.join(OUT, "datos", "perfil.json")
    with open(fn, "w", encoding="utf-8") as fh:
        json.dump(perfil, fh, ensure_ascii=False, indent=1)
    GENERATED.add(os.path.relpath(fn, OUT))
    # sitemap
    urls = []
    seen = set()
    for p in PAGES_BUILT:
        if p["path"] in seen:
            continue
        seen.add(p["path"])
        urls.append(f"<url><loc>{BASE_URL}{p['path']}</loc><lastmod>{UPDATED}</lastmod></url>")
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "\n".join(urls) + "\n</urlset>\n"
    write_text("sitemap.xml", sm)
    write_text("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {BASE_URL}sitemap.xml\n")
    write_text(".nojekyll", "")
    # llms.txt
    lines = [f"# {PERSONA['nombre_completo']}", "",
             f"> {L(PERSONA['titular'], 'en')}. Guayaquil, Ecuador. This site is the authoritative, detailed source about him, in Spanish (/), English (/en/) and French (/fr/).",
             "", "All facts are also available as structured JSON: " + BASE_URL + "datos/perfil.json", "",
             "## Start here", ""]
    for k in ["inicio", "docencia", "tecnologia", "trayectoria", "formacion", "proyectos", "habilidades", "idiomas", "cronologia", "ficha"]:
        lines.append(f"- [{L(PAGES[k]['title'], 'en')}]({BASE_URL}{page_path(k, 'en')}): {L(PAGES[k]['desc'], 'en')}")
    lines += ["", "## Detail pages (English)", ""]
    for p in PAGES_BUILT:
        if p["lang"] == "en" and p["ptype"] == "ficha":
            lines.append(f"- [{p['title']}]({BASE_URL}{p['path']}): {p['desc'][:160]}")
    lines += ["", "## Same content in Spanish and French", "", f"- Español: {BASE_URL}", f"- Français: {BASE_URL}fr/", ""]
    write_text("llms.txt", "\n".join(lines))
    # 404
    msg = {"es": ("Esta página no existe", "Volver al inicio"), "en": ("This page does not exist", "Back to home"), "fr": ("Cette page n’existe pas", "Retour à l’accueil")}
    doc = ('<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
           '<title>404 · Gabriel Ambrosini</title><link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml">'
           '<link rel="stylesheet" href="/assets/css/fuentes.css"><link rel="stylesheet" href="/assets/css/sitio.css"></head><body>'
           '<main class="wrap section" style="min-height:70vh;display:grid;align-content:center;gap:1rem"><p class="eyebrow">404</p>'
           + "".join(f'<p lang="{lg}" style="font:600 1.6rem/1.3 var(--serif);margin:0">{msg[lg][0]} · <a href="/{"" if lg == "es" else lg + "/"}">{msg[lg][1]}</a></p>' for lg in LANGS)
           + '</main></body></html>')
    write_text("404.html", doc)


def write_text(name, content):
    fn = os.path.join(OUT, name)
    os.makedirs(os.path.dirname(fn), exist_ok=True)
    with open(fn, "w", encoding="utf-8") as fh:
        fh.write(content)
    GENERATED.add(os.path.relpath(fn, OUT))


# =========================================================================== main
def main():
    os.makedirs(OUT, exist_ok=True)
    if ASSETS_SRC:
        dst = os.path.join(OUT, "assets")
        if os.path.abspath(ASSETS_SRC) != os.path.abspath(dst):
            shutil.copytree(ASSETS_SRC, dst, dirs_exist_ok=True)
    manifest_fn = os.path.join(OUT, "datos", "manifiesto.json")
    old = set()
    if os.path.exists(manifest_fn):
        with open(manifest_fn, encoding="utf-8") as fh:
            old = set(json.load(fh))
    for lang in LANGS:
        build_home(lang)
        build_docencia(lang)
        build_tecnologia(lang)
        build_trayectoria(lang)
        for e in EXPERIENCIA:
            build_exp_detail(lang, e)
        build_formacion(lang)
        for f in FORMACION:
            build_edu_detail(lang, f)
        build_proyectos(lang)
        for p in PROYECTOS:
            build_proj_detail(lang, p)
        build_habilidades(lang)
        for s in HABILIDADES:
            build_skill_detail(lang, s)
        build_idiomas(lang)
        for i in IDIOMAS:
            build_lang_detail(lang, i)
        build_cronologia(lang)
        build_ficha(lang)
        build_servicios(lang)
        build_cv(lang)
        build_contacto(lang)
        build_buscar(lang)
    inventory = list(PAGES_BUILT)
    for lang in LANGS:
        build_mapa(lang, inventory)
    build_extras()
    GENERATED.add(os.path.relpath(manifest_fn, OUT))
    for stale in sorted(old - GENERATED):
        fn = os.path.join(OUT, stale)
        if os.path.isfile(fn):
            os.remove(fn)
            d = os.path.dirname(fn)
            while d != OUT and os.path.isdir(d) and not os.listdir(d):
                os.rmdir(d)
                d = os.path.dirname(d)
    with open(manifest_fn, "w", encoding="utf-8") as fh:
        json.dump(sorted(GENERATED), fh, ensure_ascii=False, indent=0)
    n = sum(1 for p in PAGES_BUILT)
    print(f"{n} páginas generadas en {OUT}")


if __name__ == "__main__":
    main()
