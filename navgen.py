#!/usr/bin/env python3
"""
navgen.py — one manifest, one nav, every served page.

THE DEFECT THIS RETIRES
Navigation was a flat 20-link bar copied by hand into 17 pages and embedded
separately in each generator's template — so kkr.html and ledger.html shipped
with no nav at all, and every manifest change meant editing N templates. This
tool makes nav_manifest.json the single source of truth and stamps the same
grouped nav onto every served page: replacing the bar where one exists,
inserting after <body> where none does.

HEADER-2026-12-10: one slim bar on every page - the crow and NEBELKRAEHE as
the home link, five plain destinations, the desk's freshness as one dated
line, one call to run the check, and one "All pages" disclosure (a <details>
element, no script) holding the whole map in plain names. Working names leave
the header; they stay on each page's own title and on the instruments page.
A group may name the health surface whose last move dates it (asof_path), read
at stamp time and omitted when unreadable. Each link keeps its title tooltip:
an explicit blurb from instruments_map.json, else the first docstring line of
the mapped module - the legend is sourced from the tools themselves, never
hand-copied. Every stamped page also loads fonts/fonts.css (fonts-ensure) and
carries the desk's icon links (icons-ensure), so the header's faces resolve
and one mark shows in every tab. The header is set in Inter Tight (DISPLAY-
2026-12-10, the operator's pick); the freshness strip stays IBM Plex Mono.
The front page is built by homegen.py, which calls render_nav() for this same
header (index.html stays on the skip list).

CACHE-2026-12-10: the site's edge tells a browser to keep a stylesheet or an
icon for four hours and a page for ten minutes, so a reader who came back
inside that time was given the new page with the old brand.css, fonts.css and
tab icon. Every stamped page now asks for those files by name and by content:
?v= and the first eight hex digits of the file's SHA-256 (version-ensure, and
the icon links). A changed file is a new address; an unchanged one stays
cached. A reference that drifts from its file is drift under --check.

MIRROR DISCIPLINE (why this cannot break desk verify)
desk.py asserts docs/kkr.html == forecasts/KKR_latest.html and
docs/ledger.html == forecasts/ledger.html. Whatever this tool does to a
mirrored docs page it does identically to its forecasts twin, so the mirror
invariant holds by construction.

Idempotent: its own output carries data-navgen="6" and is matched and replaced
whole on re-run (an older stamp is matched by the same pattern). Zero external
assets; the wordmark and the working-name tags carry translate="no".

    python navgen.py            stamp every page (prints per-page action)
    python navgen.py --check    read-only drift report; exit 1 on drift
"""
import argparse
import ast
import glob
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DOCS = HERE / "docs"
FC = HERE / "forecasts"
MANIFEST = HERE / "nav_manifest.json"
INSTRUMENTS = HERE / "instruments_map.json"

# forecasts twin -> docs page whose nav (and active state) it must share
MIRROR_TWINS = {
    "KKR_latest.html": "kkr.html",
    "ledger.html": "ledger.html",
    "ledger_full.html": "ledger_full.html",   # LEDGERVIEW-2026-09-02
}
# LEDGERVIEW-2026-09-02: a served page that is a companion of a manifest page
# lights that page's nav item rather than none.
ACTIVE_ALIAS = {"ledger_full.html": "ledger.html"}

NAV_RE = re.compile(
    r'(?:<style id="desknav-style">.*?</style>\s*)?'
    r'<nav class="desknav-unified".*?</nav>',
    re.S)
BODY_RE = re.compile(r"<body[^>]*>", re.I)
# the legacy generator bar (netz.py) — one per page, stripped so the
# manifest nav is the only site nav regardless of what any generator emits
LEGACY_NAV_RE = re.compile(r'<nav class="desknav">.*?</nav>', re.S)

# HEADER-2026-12-10: one slim bar on every page - nameplate, five plain
# destinations, the freshness line, the call to run the check, and one "All
# pages" disclosure holding the whole map in plain names. CSS only. Every
# property a host page could leak into the nav through a bare element rule
# (nav, a, summary, details) is set here, so the header reads the same on all
# of them.
# MARK-2026-12-10b (the operator's pick, 2026-12-10): the crest as drawn -
# mark_build.py's thirty-vertex outline and its eye, one path, white, the eye a
# real hole. The thick line the header drew along the throat from 2026-11-11
# left a sliver at the neck and is withdrawn, with the wing cut.
CROW = ('<svg class="ng-crow" viewBox="0 0 729 300" aria-hidden="true">'
        '<path fill="#fff" fill-rule="evenodd" d="M149 4 L258 29 L264 116 '
        'L268 125 L475 85 L486 88 L602 149 L557 168 L609 189 L553 211 L582 234 '
        'L570 237 L571 240 L725 296 L573 296 L456 257 L421 263 L271 219 L268 125 '
        'L234 138 L249 169 L202 163 L204 200 L164 159 L170 113 L186 109 L185 106 '
        'L165 92 L137 80 L4 53 Z M139.9 45.7 L160.5 45.3 L173.1 53.3 L156.6 53.5 Z">'
        '</path></svg>')

# The contents line when the manifest carries none.
DEFAULT_CONTENTS = [
    {"href": "ledger.html", "text": "Record"},
    {"href": "index.html#method", "text": "Method"},
    {"href": "findings.html", "text": "Findings"},
    {"href": "standards.html", "text": "Standards"},
    {"href": "about.html", "text": "About"},
]
# The one call to action when the manifest carries none.
DEFAULT_CTA = {"href": "verify.html", "text": "Run the check"}

# icons-ensure (HEADER-2026-12-10): the links every stamped page carries in its
# head, so the same white-on-black crow shows in every tab and on every home
# screen. A page that already links an icon has those links replaced. The files
# are rendered by mark_site.py from the CROW constant above.
# CACHE-2026-12-10: a served file's address carries its content, so a browser
# that still holds the last version asks again when the file changes.
_TEXT_ASSET = (".css", ".js", ".svg", ".txt", ".json", ".html", ".xml")


def asset_version(name):
    """'?v=' and eight hex digits of the SHA-256 of docs/<name>, or '' when the
    file cannot be read. Text is hashed LF-normalised: the bytes the site
    serves, whatever line endings the working copy was checked out with."""
    try:
        b = (DOCS / name).read_bytes()
    except OSError:
        return ""
    if name.endswith(_TEXT_ASSET):
        b = b.replace(b"\r\n", b"\n")
    return "?v=" + hashlib.sha256(b).hexdigest()[:8]


def _versioned_re(name):
    return re.compile(r'''((?:href=|url\()["']?)''' + re.escape(name)
                      + r'''(?:\?v=[0-9a-f]{8})?(?=["')])''')


# version-ensure: the two shared stylesheets, wherever a page links or imports them
VERSIONED = tuple((n, _versioned_re(n)) for n in ("fonts/fonts.css", "brand.css"))


def icon_links():
    return ('<link rel="icon" href="favicon.ico%s" sizes="32x32">\n'
            '<link rel="icon" type="image/svg+xml" href="favicon.svg%s">\n'
            '<link rel="apple-touch-icon" href="apple-touch-icon.png%s">'
            % (asset_version("favicon.ico"), asset_version("favicon.svg"),
               asset_version("apple-touch-icon.png")))


ICON_LINKS = icon_links()
# ICONQUOTE-2026-12-10: the rel may be quoted either way. The first cut matched
# double quotes only, so four generated pages (fogsim, kkr, ledger_full, report)
# kept their template's own two icon links (the whole bird, from crow_mark.svg)
# beside the desk's three.
ICON_RE = re.compile(
    r'''[ \t]*<link\b[^>]*\brel=(["']?)(?:shortcut icon|alternate icon|icon|apple-touch-icon)\1(?=[\s>/])[^>]*>[ \t]*\n?''',
    re.I)

_N = ".desknav-unified"
STYLE = (
    '<style id="desknav-style">'
    + _N + '{display:block;position:relative;z-index:40;margin:0;padding:0;'
    'border:0;background:#000;color:#fff;text-align:left;'
    'container-type:inline-size;'
    "font:400 15px/1.3 'Inter Tight','IBM Plex Sans',system-ui,sans-serif;"
    'letter-spacing:0;text-transform:none;-webkit-font-smoothing:antialiased}'
    + _N + ' *{box-sizing:border-box}'
    + _N + ' a,' + _N + ' summary,' + _N + ' details,' + _N + ' span,'
    + _N + ' div,' + _N + ' i{margin:0;padding:0;border:0;background:none;float:none;'
    'font:inherit;letter-spacing:inherit;text-transform:inherit;'
    'text-decoration:none;clip-path:none}'
    + _N + ' a:focus-visible,' + _N + ' summary:focus-visible'
    '{outline:2px solid #fff;outline-offset:3px}'
    # the gutter a host page already gives the nav (a padded or narrow body) is
    # taken off the nav's own, so the header lines up with the page under it
    + _N + ' .ng-in{max-width:1240px;margin:0 auto;padding:0 max(0px,'
    'calc(clamp(16px,5cqi,72px) - (100vw - 100cqi)/2))}'
    # FRESHLINE-2026-09-02: one freshness line per page, from docs/health.json -
    # a quiet strip above the bar, in words
    + _N + ' .ng-util{display:flex;justify-content:flex-end;align-items:center;'
    'min-height:32px;border-bottom:1px solid rgba(255,255,255,.12)}'
    + _N + ' .ng-fresh{display:inline-flex;align-items:center;gap:9px;'
    'min-height:32px;white-space:nowrap;'
    "font:400 11.5px/1.2 'IBM Plex Mono',monospace;color:#8d929b}"
    + _N + ' .ng-fresh i{display:block;flex:none;width:7px;height:7px;'
    'border-radius:50%;background:#8d929b}'
    + _N + ' .ng-fresh.ok i{background:#4E9E71}'
    + _N + ' .ng-fresh.late i{background:#c9a04a}'
    + _N + ' .ng-fresh.stale i{background:#C05149}'
    + _N + ' .ng-fresh .ng-fc{color:#6b7079}'
    + _N + ' .ng-fresh:hover,' + _N + ' .ng-fresh:hover .ng-fc{color:#fff}'
    + _N + ' .ng-bar{position:relative;display:flex;align-items:center;'
    'gap:0 28px;min-height:92px;border-bottom:1px solid rgba(255,255,255,.22)}'
    + _N + ' .ng-brand{display:inline-flex;flex:none;align-items:center;gap:18px;'
    'min-height:44px;color:#fff}'
    + _N + ' svg,' + _N + ' b{margin:0;padding:0;border:0;background:none;'
    'min-width:0;max-width:none;float:none}'
    # the crow at a size where its eye and its cuts resolve on a 1x screen
    + _N + ' .ng-crow{display:block;flex:none;width:124px;height:auto}'
    + _N + " .ng-word{font:500 20px/1 'Cinzel',serif;letter-spacing:.22em;"
    'color:#fff}'
    + _N + ' .ng-toc{display:flex;flex:none;gap:0 28px;margin-left:14px}'
    + _N + ' .ng-toc a{display:inline-flex;align-items:center;min-height:44px;'
    'color:#c4c7cc;font-size:15px;font-weight:500}'
    + _N + ' .ng-toc a:hover{color:#fff}'
    + _N + ' .ng-toc a[aria-current="page"]{color:#fff;'
    'box-shadow:inset 0 -2px 0 #fff}'
    + _N + ' .ng-cta{display:inline-flex;flex:none;align-items:center;'
    'min-height:40px;margin-left:auto;padding:0 18px;border:1px solid #fff;'
    'color:#fff;font-size:14px;font-weight:500;white-space:nowrap}'
    + _N + ' .ng-cta:hover,' + _N + ' .ng-cta[aria-current="page"]'
    '{background:#fff;color:#000}'
    + _N + ' .ng-all{flex:none}'
    + _N + ' .ng-all>summary{display:inline-flex;align-items:center;gap:11px;'
    'min-height:44px;list-style:none;cursor:pointer;user-select:none;'
    'color:#fff;font-size:14px;font-weight:500;white-space:nowrap}'
    + _N + ' .ng-all>summary::-webkit-details-marker{display:none}'
    + _N + ' .ng-all>summary::before{content:none}'
    # two rules for a menu, one when it is open
    + _N + " .ng-all>summary::after{content:'';display:block;width:18px;"
    'height:8px;border-top:1.5px solid #fff;border-bottom:1.5px solid #fff}'
    + _N + ' .ng-all[open]>summary::after{height:0;border-bottom:0}'
    + _N + ' .ng-all>summary:hover{text-decoration:underline;'
    'text-underline-offset:6px}'
    + _N + ' .ng-s2{display:none}'
    + _N + ' .ng-map{position:absolute;left:0;right:0;top:100%;z-index:41;'
    'display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:8px 32px;'
    'padding:28px 0 26px;background:#000}'
    # the open map's ground runs the full width of the header, gutters included,
    # so nothing on the page shows beside it
    + _N + " .ng-map::before{content:'';position:absolute;z-index:-1;top:0;"
    'bottom:0;left:50%;width:100cqi;transform:translateX(-50%);background:#000;'
    'border-bottom:1px solid rgba(255,255,255,.22)}'
    + _N + ' .ng-prim{display:none}'
    + _N + ' .ng-gl{display:block;padding:0 0 10px;font-size:13px;'
    'font-weight:500;line-height:1.4;color:#8d929b}'
    + _N + ' .ng-gd{display:block;padding-top:10px;font-size:13px;'
    'line-height:1.4;color:#8d929b;border-top:1px solid rgba(255,255,255,.12)}'
    + _N + ' .ng-grp a{display:block;padding:9px 0;color:#fff;font-size:15px;'
    'line-height:1.3;border-top:1px solid rgba(255,255,255,.12)}'
    + _N + ' .ng-grp a:hover{text-decoration:underline;'
    'text-underline-offset:4px}'
    + _N + ' .ng-grp a[aria-current="page"]{font-weight:600;'
    'box-shadow:inset 2px 0 0 #fff;padding-left:12px}'
    + _N + ' .ng-foot{grid-column:1/-1;display:flex;flex-wrap:wrap;'
    'gap:6px 28px;margin-top:10px;padding-top:16px;'
    'border-top:1px solid rgba(255,255,255,.12);font-size:13px;'
    'line-height:1.5;color:#8d929b}'
    + _N + ' .ng-foot a{color:#c4c7cc;text-decoration:underline;'
    'text-decoration-color:rgba(255,255,255,.35);text-underline-offset:4px}'
    + _N + ' .ng-foot a:hover{color:#fff}'
    '@container (max-width:1240px){'
    + _N + ' .ng-bar{gap:0 22px}'
    + _N + ' .ng-crow{width:104px}'
    + _N + ' .ng-word{font-size:18px}'
    + _N + ' .ng-toc{gap:0 22px;margin-left:4px}}'
    '@container (max-width:1060px){'
    + _N + ' .ng-fresh .ng-fc{display:none}'
    + _N + ' .ng-toc{gap:0 18px;margin-left:0}'
    + _N + ' .ng-cta{padding:0 14px}}'
    '@container (max-width:1000px){'
    + _N + ' .ng-bar{gap:0 18px;min-height:80px}'
    + _N + ' .ng-crow{width:112px}'
    + _N + ' .ng-word{font-size:19px}'
    + _N + ' .ng-toc,' + _N + ' .ng-cta{display:none}'
    + _N + ' .ng-fresh .ng-fc{display:none}'
    + _N + ' .ng-all{margin-left:auto}'
    + _N + ' .ng-s1{display:none}'
    + _N + ' .ng-s2{display:inline}'
    + _N + ' .ng-map{grid-template-columns:repeat(2,minmax(0,1fr));'
    'gap:26px 32px;padding:8px 0 26px}'
    + _N + ' .ng-prim{display:block;grid-column:1/-1;padding-bottom:14px}'
    + _N + ' .ng-prim a{display:flex;align-items:center;min-height:52px;'
    'color:#fff;font-size:19px;font-weight:500;'
    'border-bottom:1px solid rgba(255,255,255,.12)}'
    + _N + ' .ng-prim a[aria-current="page"]{box-shadow:inset 2px 0 0 #fff;'
    'padding-left:12px}}'
    '@container (max-width:600px){'
    + _N + ' .ng-bar{min-height:72px}'
    + _N + ' .ng-crow{width:96px}'
    + _N + ' .ng-brand{gap:12px}'
    + _N + ' .ng-word{font-size:15px;letter-spacing:.2em}'
    + _N + ' .ng-map{grid-template-columns:minmax(0,1fr)}'
    + _N + ' .ng-grp a{padding:12px 0}}'
    '@container (max-width:372px){'
    + _N + ' .ng-crow{width:78px}'
    + _N + ' .ng-brand{gap:10px}'
    + _N + ' .ng-word{font-size:13.5px;letter-spacing:.16em}}'
    '@media print{' + _N + ' .ng-toc,' + _N + ' .ng-cta,' + _N + ' .ng-all,'
    + _N + ' .ng-util{display:none}}'
    # SMOOTH-2026-12-10: hover and focus changes ease instead of snapping; the
    # All-pages panel fades; a move from one page of the site to another
    # cross-fades with the header held still (cross-document view transitions,
    # where the browser has them). Opacity only on the panel: a transform there
    # would re-anchor the absolutely placed map. All of it sits under the
    # reader's motion preference, and a browser without a feature skips it.
    + _N + ' a,' + _N + ' summary{transition:color .16s cubic-bezier(.2,.7,.2,1),'
    'background-color .16s cubic-bezier(.2,.7,.2,1),border-color .16s cubic-bezier(.2,.7,.2,1),'
    'text-decoration-color .16s cubic-bezier(.2,.7,.2,1)}'
    '@media (prefers-reduced-motion:no-preference){'
    '@view-transition{navigation:auto}'
    + _N + '{view-transition-name:desknav}'
    '::view-transition-old(root),::view-transition-new(root){animation-duration:.24s}'
    + _N + ' .ng-all::details-content{opacity:0;transition:opacity .22s cubic-bezier(.2,.7,.2,1),'
    'content-visibility .22s allow-discrete}'
    + _N + ' .ng-all[open]::details-content{opacity:1}'
    'html{scroll-behavior:smooth}'
    '}'
    '</style>')


def load_manifest():
    return json.loads(MANIFEST.read_text(encoding="utf-8-sig"))


def load_titles():
    """href -> tooltip. Explicit 'blurb' wins; else first docstring line of
    the mapped 'module'. Absent map, unreadable module, or missing docstring
    all degrade to no tooltip — never to a guess."""
    if not INSTRUMENTS.exists():
        return {}
    try:
        m = json.loads(INSTRUMENTS.read_text(encoding="utf-8-sig"))
    except Exception:
        print("  WARN: instruments_map.json unreadable - tooltips skipped",
              file=sys.stderr)
        return {}
    out = {}
    for href, spec in m.items():
        if not isinstance(spec, dict):
            continue
        blurb = spec.get("blurb")
        if not blurb and spec.get("module"):
            mod = HERE / spec["module"]
            if mod.exists():
                try:
                    doc = ast.get_docstring(
                        ast.parse(mod.read_text(encoding="utf-8",
                                                errors="replace")))
                    if doc:
                        blurb = doc.strip().splitlines()[0].strip()
                except Exception:
                    blurb = None
        if blurb:
            out[href] = blurb
    return out


def _esc(s):
    return (s.replace("&", "&amp;").replace('"', "&quot;")
             .replace("<", "&lt;").replace(">", "&gt;"))


def _asof(health, path):
    """ARCHIVE date: the day a group's source of record last moved, read from
    the health face. Absent or unreadable -> '' and the line is omitted."""
    try:
        for s in (health or {}).get("surfaces") or []:
            if s.get("path") == path and s.get("last_moved_utc"):
                return str(s["last_moved_utc"])[:10]
    except Exception:
        pass
    return ""


def render_nav(manifest, active):
    titles = render_nav.titles
    health = render_nav.health
    contents = manifest.get("contents") or DEFAULT_CONTENTS
    cta = manifest.get("cta") or DEFAULT_CTA
    parts = [STYLE,
             # GRID-2026-11-11: a page the manifest lists under as_built keeps its
             # own layout; brand.css reads the mark.
             '<nav class="desknav-unified" data-navgen="6"'
             + (' data-grid="off"' if active in set(manifest.get("as_built", [])) else '')
             + ' aria-label="site">',
             '<div class="ng-in">' + render_fresh(health)   # FRESHLINE-2026-09-02
             + '<div class="ng-bar">',
             '<a class="ng-brand" href="index.html" translate="no">' + CROW +
             '<span class="ng-word">NEBELKR&Auml;HE</span></a>',
             '<div class="ng-toc">']
    for ln in contents:
        cur = ' aria-current="page"' if ln["href"] == active else ""
        parts.append(f'<a{cur} href="{ln["href"]}">{ln["text"]}</a>')
    parts.append('</div>')
    cur = ' aria-current="page"' if cta["href"] == active else ""
    parts.append(f'<a class="ng-cta"{cur} href="{cta["href"]}">{cta["text"]}</a>')
    parts.append('<details class="ng-all"><summary><span class="ng-s1">All pages'
                 '</span><span class="ng-s2">Menu</span></summary>'
                 '<div class="ng-map"><div class="ng-prim">')
    # the bar's own links again, shown only where the bar has no room for them
    for ln in list(contents) + [cta]:
        cur = ' aria-current="page"' if ln["href"] == active else ""
        parts.append(f'<a{cur} href="{ln["href"]}">{ln["text"]}</a>')
    parts.append('</div>')
    for g in manifest.get("groups", []):
        date = _asof(health, g["asof_path"]) if g.get("asof_path") else ""
        note = g.get("asof_note", "as of")
        gd = f'<span class="ng-gd">{_esc(note)} {date}</span>' if date else ""
        parts.append(f'<div class="ng-grp"><span class="ng-gl">{g["label"]}</span>')
        for ln in g.get("links", []):
            cur = ' aria-current="page"' if ln["href"] == active else ""
            tip = titles.get(ln["href"])
            t = f' title="{_esc(tip)}"' if tip else ""
            parts.append(f'<a{cur}{t} href="{ln["href"]}">{ln["text"]}</a>')
        parts.append(gd + "</div>")
    foot = [f'<a href="{ln["href"]}">{ln["text"]}</a>'
            for ln in manifest.get("external", [])]
    if foot:
        parts.append('<div class="ng-foot">' + "".join(foot) + '</div>')
    parts.append("</div></details></div></div></nav>")
    return "".join(parts)


render_nav.titles = {}
render_nav.health = None   # FRESHLINE-2026-09-02


def load_health():
    """FRESHLINE-2026-09-02: the health face, read at stamp time. Missing or
    unreadable -> None, and the line is omitted rather than guessed."""
    p = DOCS / "health.json"
    if not p.exists():
        print("  NOTE: docs/health.json absent - freshness line omitted",
              file=sys.stderr)
        return None
    try:
        h = json.loads(p.read_text(encoding="utf-8-sig"))
        if not h.get("as_of") or not isinstance(h.get("summary"), dict):
            raise ValueError("as_of or summary missing")
        return h
    except Exception as ex:
        print(f"  NOTE: docs/health.json unreadable ({type(ex).__name__}) - "
              "freshness line omitted", file=sys.stderr)
        return None


def render_fresh(h):
    """FRESHLINE-2026-09-02: the line itself, in words, as a quiet strip above
    the bar. The worst state names the dot's colour; the whole line opens the
    health face. Unreadable health -> '' and the strip is omitted."""
    if not h:
        return ""
    s = h.get("summary") or {}
    worst = str(h.get("worst") or "").upper()
    cls = {"OK": "ok", "LATE": "late", "STALE": "stale"}.get(worst, "")
    asof = str(h.get("as_of"))[:16].replace("T", " ") + "Z"
    n = {k: int(s.get(k, 0) or 0) for k in ("OK", "LATE", "STALE", "EVENT", "NO-DATE")}
    # PENDING (a surface regenerated and not yet committed when health ran) is
    # not in health.py's summary. It is counted from the rows, so the words
    # account for every surface the face lists (PENDING-2026-12-10: the first
    # cut of this line said "11 on schedule" of 26 and left eight out).
    pend = sum(1 for x in (h.get("surfaces") or [])
               if str((x or {}).get("state") or "").upper() == "PENDING")
    counts = (f"{n['OK']} on schedule, "
              + (f"{pend} pending, " if pend else "")
              + f"{n['LATE']} late, {n['STALE']} stale, {n['EVENT']} event-driven"
              + (f", {n['NO-DATE']} undated" if n["NO-DATE"] else ""))
    tip = _esc(f"Desk health as of {asof}: {counts}. health.py grades every "
               "served surface against the cadence the desk committed to in "
               "health_expect.json.")
    return (f'<div class="ng-util"><a class="ng-fresh {cls}" href="health.html" '
            f'title="{tip}"><i></i><span>Desk as of {_esc(asof)}</span>'
            f'<span class="ng-fc">{_esc(counts)}</span></a></div>')


def tracked_docs_pages():
    """Serve-scope discipline, same as site_audit: only tracked docs pages.
    A gitignored scratch page (warroom and its kin) is not a served surface
    and a generator has no business writing into it. Falls back to the raw
    glob only when git is unavailable, and says so."""
    try:
        r = subprocess.run(["git", "ls-files", "--", "docs/*.html",
                            ":!docs/**/*.html"],
                           cwd=str(HERE), capture_output=True, text=True,
                           timeout=15)
        if r.returncode == 0 and r.stdout.strip():
            # NAVGONE-2026-11-10: a tracked page that has left the disk is on its way out
            # of the index (the publish stages the removal after this runs). It is no
            # served surface any more and there is nothing to stamp.
            return [p for p in (HERE / line.strip() for line in r.stdout.splitlines()
                                if line.strip()) if p.exists()]
    except Exception:
        pass
    print("  WARN: git scoping unavailable - falling back to disk glob; "
          "untracked scratch pages may be touched", file=sys.stderr)
    return [Path(f) for f in sorted(glob.glob(str(DOCS / "*.html")))]


def stamp(path, nav_html):
    """Return (action, new_text_or_None): 'replaced' | 'inserted' | 'current' | 'no-body'.
    Also strips the legacy generator nav so exactly one site nav remains."""
    s = path.read_text(encoding="utf-8")
    legacy = LEGACY_NAV_RE.search(s)
    if legacy:
        s = s[:legacy.start()] + s[legacy.end():].lstrip("\n")
    m = NAV_RE.search(s)
    if m:
        if m.group(0) == nav_html and not legacy:
            return "current", None
        new = s[:m.start()] + nav_html + s[m.end():]
        return "replaced", new
    b = BODY_RE.search(s)
    if not b:
        return "no-body", None
    return "inserted", s[:b.end()] + "\n" + nav_html + s[b.end():]


def manifest_hrefs(manifest):
    out = []
    for g in manifest.get("groups", []):
        out += [ln["href"] for ln in g.get("links", [])]
    out += [ln["href"] for ln in manifest.get("external", [])]
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true",
                    help="read-only drift report; exit 1 on drift")
    ap.add_argument("--strip", metavar="FILE",
                    help="remove a navgen stamp from one file (undo for a page "
                         "that should never have been touched)")
    a = ap.parse_args()

    if a.strip:
        sp = Path(a.strip)
        if not sp.is_absolute():
            sp = HERE / a.strip
        if not sp.exists():
            print(f"--strip: {sp} not found", file=sys.stderr)
            return 1
        t = sp.read_text(encoding="utf-8")
        m = NAV_RE.search(t)
        if not m:
            print(f"--strip: no navgen stamp in {sp.name} - nothing to do")
            return 0
        sp.write_text(t[:m.start()] + t[m.end():].lstrip("\n"),
                      encoding="utf-8")
        print(f"--strip: stamp removed from {sp.name}")
        return 0

    if not MANIFEST.exists():
        print("nav_manifest.json not found beside navgen.py", file=sys.stderr)
        return 1
    if not DOCS.is_dir():
        print("docs/ not found beside navgen.py", file=sys.stderr)
        return 1

    manifest = load_manifest()
    render_nav.titles = load_titles()
    render_nav.health = load_health()   # FRESHLINE-2026-09-02
    skip = set(manifest.get("skip", []))

    # sanity: every manifest link must point at a real served page
    missing = [h for h in manifest_hrefs(manifest)
               if not h.startswith("http") and not (DOCS / h).exists()]
    if missing:
        print("manifest points at pages that do not exist: "
              + ", ".join(missing), file=sys.stderr)
        return 1

    targets = []
    for p in sorted(tracked_docs_pages()):
        if p.name in skip:
            continue
        targets.append((p, ACTIVE_ALIAS.get(p.name, p.name)))
    for twin, active_as in MIRROR_TWINS.items():
        tp = FC / twin
        _act = ACTIVE_ALIAS.get(active_as, active_as)
        if tp.exists() and active_as not in skip:
            targets.append((tp, _act))
        # LEDGERVIEW-2026-09-02: the served side of a twin is stamped here too,
        # tracked or not, so the pair cannot drift between add -A and verify on
        # the first publish that carries a new served page.
        dp = DOCS / active_as
        if dp.exists() and active_as not in skip and all(_p != dp for _p, _ in targets):
            targets.append((dp, _act))

    drift, wrote = 0, 0
    for path, active in targets:
        nav_html = render_nav(manifest, active)
        action, new = stamp(path, nav_html)
        # canonical-ensure (KK17): every stamped page carries one
        # <link rel="canonical"> derived from its basename, so
        # regenerated faces self-heal on the next ship like the nav.
        base = new if new is not None else path.read_text(encoding="utf-8")
        canon = ('<link rel="canonical" href="https://retroprescientaudit.com/'
                 + active + '">')
        if 'rel="canonical"' not in base and "</title>" in base:
            base = base.replace("</title>", "</title>\n" + canon, 1)
            if action == "current":
                action = "inserted"
            new = base
        elif new is not None:
            new = base
        # fonts-ensure (HEADER-2026-11-11): the header names IBM Plex and Cinzel;
        # thirteen pages never linked the self-hosted faces. Same shape as the
        # brand-ensure below; @font-face carries no cascade, so order is free.
        fcss = '<link rel="stylesheet" href="fonts/fonts.css">'
        if 'fonts/fonts.css' not in base and "</head>" in base:
            base = base.replace("</head>", fcss + "\n</head>", 1)
            if action == "current":
                action = "inserted"
            new = base
        elif 'fonts/fonts.css' not in base:
            # FONTS-2026-12-10: a page with no closing head tag never took the
            # link, so its header was drawn in whatever faces the reader's
            # machine had. It takes the link where it takes the icon links:
            # above its body tag, or above the stamp where it has neither.
            _fm = BODY_RE.search(base) or NAV_RE.search(base)
            if _fm:
                base = base[:_fm.start()] + fcss + "\n" + base[_fm.start():]
                if action == "current":
                    action = "inserted"
                new = base
        elif new is not None:
            new = base
        # brand-ensure (KK30): every stamped page loads brand.css at end of
        # head, after its inline styles, so one file governs the palette.
        bcss = '<link rel="stylesheet" href="brand.css">'
        if 'href="brand.css' not in base and "</head>" in base:
            base = base.replace("</head>", bcss + "\n</head>", 1)
            if action == "current":
                action = "inserted"
            new = base
        elif new is not None:
            new = base
        # version-ensure (CACHE-2026-12-10): each reference to a shared
        # stylesheet carries the file's content as ?v=, so a changed stylesheet
        # reaches a returning reader with the page that needs it.
        for _an, _are in VERSIONED:
            _av = asset_version(_an)
            _vb = _are.sub(lambda _m: _m.group(1) + _an + _av, base)
            if _vb != base:
                base = _vb
                if action == "current":
                    action = "inserted"
                new = base
        # icons-ensure (HEADER-2026-12-10): one mark in every tab. Whatever icon
        # links a page's head carries are replaced by the desk's three. A page
        # with no closing head tag takes them just above its body tag, or above
        # the stamp where it has neither.
        _he = base.find("</head>")
        if _he < 0:
            _bm = BODY_RE.search(base) or NAV_RE.search(base)
            _he = _bm.start() if _bm else -1
        if _he >= 0:
            want_head = (ICON_RE.sub("", base[:_he]).rstrip("\n")
                         + "\n" + ICON_LINKS + "\n")
            if want_head != base[:_he]:
                base = want_head + base[_he:]
                if action == "current":
                    action = "inserted"
                new = base
        rel = path.relative_to(HERE)
        if a.check:
            if action != "current":
                drift += 1
                print(f"  DRIFT   {rel}  ({action})")
        else:
            if action in ("replaced", "inserted"):
                path.write_text(new, encoding="utf-8")
                wrote += 1
                print(f"  {action:8s} {rel}")
            elif action == "current":
                print(f"  current  {rel}")
            else:
                print(f"  SKIPPED  {rel}  (no <body> tag found)")

    if a.check:
        if drift:
            print(f"NAV · {drift} page(s) drifted from the manifest")
            return 1
        print(f"NAV · {len(targets)} page(s) match the manifest")
        return 0
    print(f"NAV · {wrote} page(s) stamped, {len(targets)-wrote} already current")
    if skip:
        print(f"NAV · skipped by manifest: {', '.join(sorted(skip))}")
    # HOME-2026-12-10: the front page is a build product of the same run, so
    # every path that stamps the nav (publish.bat, desk.py ship, a ledger
    # render) also rebuilds it from docs/ledger.json. A failed build keeps the
    # page on disk and never fails the stamp.
    _hg = HERE / "homegen.py"
    if "index.html" in skip and _hg.exists():
        try:
            _r = subprocess.run([sys.executable, str(_hg)], cwd=str(HERE),
                                capture_output=True, text=True,
                                errors="replace", timeout=120)
            print((_r.stdout + _r.stderr).strip()
                  or "HOME - homegen.py printed nothing; index.html as on disk")
        except Exception as _ex:
            print(f"HOME - homegen.py did not run ({type(_ex).__name__}); "
                  "index.html as on disk")
    return 0


if __name__ == "__main__":
    sys.exit(main())
