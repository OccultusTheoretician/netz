#!/usr/bin/env python3
"""
homegen.py - the front page, built from the record at every publish.

WHY IT EXISTS

docs/index.html was written once, by hand, with a dated snapshot of the ledger in
its markup and a script that redrew every figure in the reader's browser. A
reader with scripts on saw the last publish; a crawler, a link preview or a
reader with scripts off saw the day the page was written. On a site whose claim
is a complete record, the front page carried a stale one. HOME-2026-12-10: the
page is a build product. Every figure on it is computed here, from the same
docs/ledger.json the seal printed on the page commits, and written into the
markup. Nothing on the page waits for a script.

    python homegen.py            build docs/index.html
    python homegen.py --check    read-only: exit 1 if the page on disk differs
    python homegen.py --strict   exit 1 on a failed build (default: keep the
                                 page on disk, say so, exit 0)

WHAT IT READS

    docs/ledger.json     the record: every figure, the chart, the docket, the
                         forecaster table, the latest verdicts, the seal
    nav_manifest.json    through navgen.render_nav(), so the front page carries
    docs/health.json     the same header as every stamped page
    docs/findings.html   the count of findings, the three latest and the
                         page's own opening line (omitted if unreadable)
    docs/fonts/fonts.css and the three icon files, for the ?v= each link to
                         them carries (navgen.asset_version)

THE SEAL is SHA-256 over the LF-normalised bytes of docs/ledger.json - the bytes
the site serves. A working tree checked out through autocrlf is a different
document; a digest of it verifies against nothing a reader can download.

DETERMINISM: the output is a function of the inputs. No clock is read; "today"
is the date of the ledger's own as_of. Two runs over the same files write the
same page, so --check can gate a publish.

FAIL-SOFT: a ledger that cannot be read leaves the page on disk untouched and
exits 0, so a front-page problem never stops a publish of the record itself.
The line it prints says which page is being served.

publish.bat runs this after navgen.py. index.html stays on the nav manifest's
skip list: navgen stamps every other page, this file builds that one.

Standard library only. ASCII source; the page is written as UTF-8.

Layout and the lines new to the page were drafted by the desk's assistant
(claude-fable-5-2) under the operator's direction, 2026-12-10. DRAFT tier until
the operator's adoption, which the landing patch records.

HOME-2026-12-10b: the operator's picks of 2026-12-10, from three first screens
and two faces shown to him: the statement beside the count (the five figures
and their date sit in the first screen, each beside the mark the chart draws it
with), set in Inter Tight; data stays IBM Plex Mono. The public-test line sits
under the two buttons at every width, and on a touch screen a day's figures
stay on screen after the tap.

HOME-2026-12-10c (stage 7): the audit in front. The headline is the line that
the operator's ("Audit the Future"), with the mechanism
under it; the first-screen count is the audit's own (sealed,
adjudicated with its hits and misses, open, void, forecasters and how many are
baselines by rule, findings printed against the desk); the sentence on how
prediction claims are usually told moves up as a statement of its own; the
latest findings are listed on the page, read at build from docs/findings.html.
Every sentence was already on the site; only labels are new. One load sequence,
hover and focus transitions; all motion sits under prefers-reduced-motion.
"""

import argparse
import hashlib
import html
import json
import re
import sys
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
DOCS = HERE / "docs"
LEDGER = DOCS / "ledger.json"
OUT = DOCS / "index.html"

sys.path.insert(0, str(HERE))
import navgen  # noqa: E402  (the header, the crow and the icon links live there)

MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
       "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
FLOOR = 30          # RPAS: under thirty resolved, a score prints as noise
DOCKET_ROWS = 5
SOON_DAYS = 14

# chart geometry, in SVG units: one column per day, one tick per forecast
COL = 10.0          # column pitch
TICK_W = 7.0        # tick length (the stroke width of the day's stack)
VOID_W = 3.0
PITCH = 2.4         # vertical pitch of one forecast
DASH = 1.4          # tick thickness
GAP0 = 2.5          # clear space between the line and the first tick
PAD = 8.0

# The plain kind printed beside a forecaster's tag, by the tag's first segment.
KINDS = {
    "control": "Baseline, by rule",
    "lmstudio": "Local model",
    "manual": "Frontier model",
    "operator": "Human",
}
KIND_OTHER = "Instrument"


def esc(s):
    return html.escape(str(s if s is not None else ""), quote=True)


def num(n):
    return f"{int(n):,}"


def r2(x):
    s = f"{x:.2f}".rstrip("0").rstrip(".")
    return s if s not in ("", "-0") else "0"


def day_no(s):
    return date(int(s[0:4]), int(s[5:7]), int(s[8:10])).toordinal()


def iso(n):
    return date.fromordinal(n).isoformat()


def dm(s):
    return f"{int(s[8:10])} {MON[int(s[5:7]) - 1]}"


def dmy(s):
    return f"{dm(s)} {s[0:4]}"


def clip(s, n):
    s = str(s or "")
    if len(s) <= n:
        return s
    t = s[:n]
    i = t.rfind(" ")
    if i > n * 0.6:
        t = t[:i]
    return t.rstrip(" ,;:.") + "\u2026"


def domain_canon(d):
    """One bucket per row, the same cut the ledger viewer makes (kkr.py)."""
    s = str(d or "").strip().lower().replace("_", "/").replace("-", "/")
    head = s.split("/")[0]
    if head == "military":
        return "military"
    if head in ("economic", "economics", "markets", "market"):
        return "economics"
    if head == "public":
        return "public_health"
    if head == "ai":
        return "ai-claims"
    return head or "other"


def kind_of(tag):
    return KINDS.get(str(tag).split("/")[0], KIND_OTHER)


# --------------------------------------------------------------------------
# the record, read once
# --------------------------------------------------------------------------
def read_record():
    raw = LEDGER.read_bytes()
    seal = hashlib.sha256(raw.replace(b"\r\n", b"\n")).hexdigest()
    data = json.loads(raw.decode("utf-8"))
    rows = []
    for p in data["projections"]:
        rows.append({
            "i": str(p.get("id") or ""),
            "a": str(p.get("model") or "?"),
            "d": str(p.get("date_issued") or ""),
            "dl": str(p.get("deadline") or ""),
            "s": str(p.get("status") or ""),
            "p": int(p.get("probability") or 0),
            "dom": domain_canon(p.get("domain")),
            "st": str(p.get("statement") or ""),
            "rd": str(p.get("resolved_date") or ""),
        })
    rows = [r for r in rows if len(r["d"]) >= 10]
    if not rows:
        raise ValueError("the ledger carries no dated rows")
    return {"rows": rows, "seal": seal, "as_of": str(data.get("as_of") or "")}


FINDINGS = DOCS / "findings.html"
_FSEC = re.compile(r'<section id="(f\d+)">\s*<div class="wrap">\s*<h2>(.*?)</h2>\s*'
                   r'<div class="meta">(.*?)</div>', re.S)


def _plain(x):
    return html.unescape(re.sub(r"<[^>]+>", "", x)).strip()


def read_findings():
    """The findings register as the page prints it: how many, the three latest
    (id, number, title, date), and the page's opening line. Fail-soft: None."""
    try:
        t = FINDINGS.read_bytes().replace(b"\r\n", b"\n").decode("utf-8")
        out = []
        for fid, h2, meta in _FSEC.findall(t):
            head = _plain(h2)
            num_, _, title = head.partition(" \u2014 ")
            d = re.search(r"DATED\s*<b>\s*(\d{4}-\d{2}-\d{2})", meta)
            if not title or not d:
                return None
            out.append({"id": fid, "n": num_, "title": title, "date": d.group(1)})
        dek = re.search(r'<p class="dek">(.*?)</p>', t, re.S)
        if not out or not dek:
            return None
        return {"n": len(out), "latest": out[::-1][:3], "dek": _plain(dek.group(1))}
    except Exception:
        return None


def compute(rec):
    R = rec["rows"]
    asof = rec["as_of"]
    first = min(r["d"] for r in R)
    last = max(r["d"] for r in R)
    today = asof[:10] if len(asof) >= 10 and asof[:10] >= last else last
    c = {"open": 0, "hit": 0, "miss": 0, "void": 0}
    for r in R:
        if r["s"] in c:
            c[r["s"]] += 1
    d0 = day_no(first)
    n_days = day_no(today) - d0 + 1
    K = {"hit": 0, "miss": 1, "open": 2, "void": 3}
    D = [[0, 0, 0, 0] for _ in range(n_days)]
    for r in R:
        k = K.get(r["s"])
        x = day_no(r["d"]) - d0
        if k is not None and 0 <= x < n_days:
            D[x][k] += 1

    # the docket: open rows of the frontier arms with the deadline still ahead,
    # the nearest deadline in each subject area, earliest five; ties to the lower id
    t = day_no(today)
    late = soon = 0
    best = {}
    for r in R:
        if r["s"] != "open" or len(r["dl"]) < 10:
            continue
        dl = day_no(r["dl"])
        if dl < t:
            late += 1
        elif t < dl <= t + SOON_DAYS:
            soon += 1
        if dl > t and r["a"].startswith("manual/"):
            b = best.get(r["dom"])
            if b is None or (r["dl"], r["i"]) < (b["dl"], b["i"]):
                best[r["dom"]] = r
    docket = sorted(best.values(), key=lambda r: (r["dl"], r["i"]))[:DOCKET_ROWS]

    # each forecaster on its own claims; no pooled score is computed anywhere
    A = {}
    for r in R:
        a = A.setdefault(r["a"], {"tag": r["a"], "issued": 0, "n": 0, "h": 0, "sq": 0.0})
        a["issued"] += 1
        if r["s"] in ("hit", "miss"):
            f = r["p"] / 100.0
            o = 1.0 if r["s"] == "hit" else 0.0
            a["n"] += 1
            a["h"] += int(o)
            a["sq"] += (f - o) * (f - o)
    allf = list(A.values())
    top = sorted((a for a in allf if a["n"] >= FLOOR),
                 key=lambda a: (-a["n"], a["tag"]))[:5]
    under = sorted((a for a in allf if 0 < a["n"] < FLOOR),
                   key=lambda a: (-a["issued"], a["tag"]))[:1]

    res = sorted((r for r in R if r["s"] in ("hit", "miss")),
                 key=lambda r: (r["rd"], r["i"]), reverse=True)[:3]

    return {"first": first, "today": today, "asof": asof, "counts": c,
            "n": len(R), "n_days": n_days, "d0": d0, "D": D,
            "late": late, "soon": soon, "docket": docket,
            "top": top, "under": under, "n_forecasters": len(allf),
            "n_baselines": sum(1 for a in allf if a["tag"].split("/")[0] == "control"),
            "findings": read_findings(),
            "verdicts": res, "seal": rec["seal"]}


# --------------------------------------------------------------------------
# the chart: one stack per day and status, dashed so each forecast is a tick
# --------------------------------------------------------------------------
def chart(m):
    D = m["D"]
    max_a = max([1] + [d[0] + d[2] + d[3] for d in D])
    max_b = max([1] + [d[1] for d in D])
    y0 = PAD + max_a * PITCH + GAP0
    W = len(D) * COL
    H = y0 + GAP0 + max_b * PITCH + PAD
    hit, miss, opn, void = [], [], [], []
    for i, (h, ms, o, v) in enumerate(D):
        x = r2(i * COL + COL / 2)
        if h:
            hit.append(f"M{x} {r2(y0 - GAP0)}v-{r2(h * PITCH - (PITCH - DASH))}")
        if o:
            opn.append(f"M{x} {r2(y0 - GAP0 - h * PITCH)}v-{r2(o * PITCH - (PITCH - DASH))}")
        if v:
            void.append(f"M{x} {r2(y0 - GAP0 - (h + o) * PITCH)}v-{r2(v * PITCH - (PITCH - DASH))}")
        if ms:
            miss.append(f"M{x} {r2(y0 + GAP0)}v{r2(ms * PITCH - (PITCH - DASH))}")
    months = []
    d0 = m["d0"]
    months.append((0, MON[int(m["first"][5:7]) - 1]))
    for i in range(1, len(D)):
        s = iso(d0 + i)
        if s[8:10] == "01":
            months.append((i, MON[int(s[5:7]) - 1]))
    # a first label crowded by the next month's is dropped; a near one is
    # marked, and hidden where the plot is narrow
    if len(months) > 1 and months[1][0] - months[0][0] < 6:
        months = months[1:]
    crowded = len(months) > 1 and months[1][0] - months[0][0] < 16
    return {"W": r2(W), "H": r2(H), "y0": r2(y0), "ratio": f"{r2(W)} / {r2(H)}",
            "line_pct": r2(y0 / H * 100),
            "hit": "".join(hit), "miss": "".join(miss),
            "open": "".join(opn), "void": "".join(void), "months": months,
            "crowded": crowded}


# --------------------------------------------------------------------------
# the page
# --------------------------------------------------------------------------
CSS = r"""
:root{color-scheme:dark;--ink:#fff;--mist:#c4c7cc;--slate:#8d929b;--rule:rgba(255,255,255,.14);--rule2:rgba(255,255,255,.24);--ease:cubic-bezier(.2,.7,.2,1)}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:#000;color:var(--ink);font:400 17px/1.55 'Inter Tight','IBM Plex Sans',system-ui,-apple-system,'Segoe UI',sans-serif;-webkit-font-smoothing:antialiased;text-rendering:optimizeLegibility}
a{color:inherit}
a:focus-visible,button:focus-visible,summary:focus-visible{outline:2px solid #fff;outline-offset:3px}
h1,h2,h3,p,ol,ul,dl,dd,figure,table,pre{margin:0;padding:0}
ol,ul{list-style:none}
.page{container-type:inline-size}
.wrap{max-width:1240px;margin:0 auto;padding:0 clamp(16px,5cqi,72px)}
.mono{font-family:'IBM Plex Mono',ui-monospace,Menlo,Consolas,monospace}
.num{font-variant-numeric:tabular-nums}
.quiet{color:var(--slate)}
.tl{color:var(--ink);text-decoration:underline;text-decoration-color:rgba(255,255,255,.4);text-decoration-thickness:1px;text-underline-offset:5px}
.tl:hover{text-decoration-color:#fff}
.btn{display:inline-flex;align-items:center;justify-content:center;min-height:52px;padding:0 28px;border:1px solid #fff;background:transparent;color:#fff;font:500 16px/1 'Inter Tight','IBM Plex Sans',system-ui,sans-serif;text-decoration:none;cursor:pointer}
.btn:hover{background:#fff;color:#000}
.btn.solid{background:#fff;color:#000}
.btn.solid:hover{background:#000;color:#fff}

/* statement */
.hero{padding:clamp(32px,3.4cqi,48px) 0 0}
.hsplit{display:grid;grid-template-columns:minmax(0,7fr) minmax(0,4fr);gap:0 clamp(32px,5cqi,80px);align-items:end}
.name{font-size:17px;font-weight:500;line-height:1.3;color:#fff}
.name sup{font-size:.62em;line-height:0}
.lede{margin-top:20px;font-size:clamp(46px,6.5cqi,94px);font-weight:600;line-height:.98;letter-spacing:-.04em;text-wrap:balance}
.dek{max-width:27em;margin-top:clamp(20px,2.2cqi,30px);font-size:clamp(18px,1.65cqi,22px);line-height:1.42;color:var(--mist);text-wrap:pretty}
.acts{display:flex;flex-wrap:wrap;align-items:center;gap:14px 16px;margin-top:clamp(28px,3.4cqi,44px)}
/* the count: the five figures and their date, each beside the mark the chart draws it with */
.count>p{padding-bottom:12px;font-size:14.5px;line-height:1.4;color:var(--mist);border-bottom:1px solid rgba(255,255,255,.34);text-wrap:balance}
.count dl>div{display:flex;justify-content:space-between;align-items:center;gap:16px;min-height:54px;padding:7px 0;border-bottom:1px solid var(--rule)}
.count dt{display:flex;align-items:flex-start;gap:10px;font-size:15px;line-height:1.3;color:var(--mist)}
.count dt>svg,.count dt>i{margin-top:2px}
.count dt svg,.count dt i{flex:none;width:14px;height:16px}
.count dt span{display:block}
.count dt small{display:flex;align-items:center;gap:5px;margin-top:2px;font-size:13px;line-height:1.3;color:var(--slate)}
.count dt small svg{width:10px;height:12px;opacity:.8}
.count dt small svg + svg,.count dt small svg:nth-of-type(2){margin-left:8px}
.count dd{font-size:clamp(26px,2.9cqi,40px);font-weight:500;line-height:1.05;letter-spacing:-.03em}
.test{flex-basis:100%;font-size:14.5px;color:var(--slate)}

/* the record, drawn */
.strip{margin-top:clamp(32px,3.6cqi,48px)}
.plot{position:relative;width:100%;max-width:2400px;margin:0 auto;touch-action:pan-y}
.plot svg{display:block;width:100%;height:auto;aspect-ratio:var(--ratio);overflow:visible}
.plot path{fill:none}
.k-hit,.k-miss{stroke:#fff}
.k-open{stroke:rgba(255,255,255,.3)}
.k-void{stroke:rgba(255,255,255,.55)}
.tick{stroke-dasharray:1.4 1}
.k-line{stroke:#fff;stroke-width:1;vector-effect:non-scaling-stroke}
.cursor{position:absolute;top:0;bottom:0;width:1px;background:rgba(255,255,255,.7);pointer-events:none;display:none}
.months{position:relative;height:30px;max-width:2400px;margin:0 auto;overflow:hidden;border-top:1px solid var(--rule)}
.months span{position:absolute;top:8px;padding-left:8px;border-left:1px solid var(--rule2);font-size:12.5px;line-height:1.1;color:var(--slate)}
.readout{min-height:24px;margin-top:14px;font-size:15px;color:var(--mist)}
.readout b{margin-right:.7em;font-weight:500;color:#fff}
.cap{max-width:46em;margin-top:10px;padding-top:16px;border-top:1px solid var(--rule);font-size:14.5px;line-height:1.55;color:var(--slate)}

/* the statement */
.band{padding:clamp(56px,8.5cqi,120px) 0 clamp(8px,1.5cqi,20px)}
.claim{max-width:21em;font-size:clamp(25px,3.25cqi,46px);font-weight:500;line-height:1.14;letter-spacing:-.026em;text-wrap:balance}

/* sections */
.sec{padding:clamp(60px,9cqi,128px) 0;border-top:1px solid var(--rule)}
.strip + .sec,.hero + .sec,.band + .sec{border-top:0}
.grid{display:grid;grid-template-columns:minmax(0,4fr) minmax(0,8fr);gap:36px 56px}
.sec h2{font-size:clamp(28px,3.4cqi,44px);font-weight:600;line-height:1.04;letter-spacing:-.032em}
.rail p{max-width:22em;margin-top:18px;font-size:16px;color:var(--mist)}
.rail .tl{display:inline-block;margin-top:20px;font-size:15.5px}
.more{margin-top:26px;font-size:15.5px}

/* start here */
.what{align-self:end;font-size:clamp(20px,2.1cqi,26px);line-height:1.36;font-weight:500;letter-spacing:-.012em;max-width:30em}
.what + .what{margin-top:.8em;color:var(--mist)}
.doors{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:0 32px;margin-top:clamp(36px,4.4cqi,60px)}
.door{display:block;padding:22px 0 8px;border-top:1px solid var(--rule2);text-decoration:none}
.door b{display:block;font-size:21px;font-weight:600;letter-spacing:-.012em;line-height:1.25}
.door span{display:block;margin-top:10px;font-size:15.5px;line-height:1.5;color:var(--mist)}
.door:hover{border-top-color:#fff}
.door:hover span{color:#fff}

/* method */
.rules{counter-reset:r;border-top:1px solid var(--rule2)}
.rules li{counter-increment:r;display:grid;grid-template-columns:2.4em minmax(0,5fr) minmax(0,7fr);gap:4px 0;align-items:baseline;padding:22px 0;border-bottom:1px solid var(--rule)}
.rules li::before{content:counter(r);font:400 13.5px/1 'IBM Plex Mono',ui-monospace,monospace;color:var(--slate)}
.rules h3{padding-right:32px}
.rules h3{font-size:21px;font-weight:600;letter-spacing:-.012em;line-height:1.25}
.rules p{font-size:16px;color:var(--mist)}

/* tables */
table{width:100%;border-collapse:collapse}
th{padding:0 0 12px;text-align:left;font-size:13.5px;font-weight:400;color:var(--slate);border-bottom:1px solid var(--rule2)}
td{padding:22px 0;vertical-align:top;border-bottom:1px solid var(--rule)}
.r{text-align:right}
.due{width:104px;font-size:16px;white-space:nowrap}
.stm p{max-width:40em;font-size:17px;line-height:1.5}
.stm>span{display:block;margin-top:8px;font-size:13px;color:var(--slate)}
.prob{width:120px;font-size:30px;font-weight:500;line-height:1;letter-spacing:-.03em;white-space:nowrap}
.prob small{font-size:.5em;font-weight:400;color:var(--slate);margin-left:2px}
.fc td{padding:15px 0;vertical-align:baseline;font-size:15px}
.fc td:first-child{padding-right:16px}
.fc .tag{font-size:14px;white-space:nowrap}
.fc .kind{color:var(--slate);white-space:nowrap;padding-right:12px}
.fc th.r,.fc td.r{width:78px}
.fc th.b,.fc td.b{width:104px}
.note{margin-top:16px;font-size:14.5px;color:var(--slate)}
.sub{margin:56px 0 18px;font-size:21px;font-weight:600;letter-spacing:-.012em}
.verd{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:0 32px;border-top:1px solid var(--rule2)}
.verd li{padding:20px 0 0}
.chip{display:inline-block;padding:4px 10px;border:1px solid #fff;font-size:13.5px;font-weight:500;line-height:1.2}
.chip.hit{background:#fff;color:#000}
.verd p{margin-top:14px;font-size:15.5px;line-height:1.5;color:var(--mist)}
.verd .mono{display:block;margin-top:10px;font-size:12.5px;color:var(--slate)}

/* findings */
.fd{border-top:1px solid var(--rule2)}
.fd a{display:grid;grid-template-columns:7.2em minmax(0,1fr) auto;gap:6px 24px;align-items:baseline;padding:22px 0;border-bottom:1px solid var(--rule);text-decoration:none}
.fd .fn{font-size:14.5px;color:var(--slate)}
.fd b{font-size:19px;font-weight:500;letter-spacing:-.01em;line-height:1.32;text-wrap:pretty}
.fd time{font-size:14.5px;color:var(--slate);white-space:nowrap}
.fd a:hover b{text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:5px}
.fc tbody tr:hover td{background:rgba(255,255,255,.04)}

/* check */
.seal{padding:26px 0;border-top:1px solid var(--rule2);border-bottom:1px solid var(--rule)}
.seal h3,.cmd h3,.part h3{font-size:14.5px;font-weight:400;color:var(--slate)}
.hash{margin-top:14px;font-size:clamp(15px,1.75cqi,21px);line-height:1.6;word-spacing:.25em;overflow-wrap:anywhere}
.seal .quiet{margin-top:10px;font-size:14.5px}
.seal .btn{margin-top:22px;min-height:46px;padding:0 22px;font-size:15px}
#seal-out{min-height:22px;margin-top:14px;font-size:14.5px;color:var(--mist);overflow-wrap:anywhere}
.cmd{padding-top:26px}
pre{margin-top:12px;padding:16px 18px;border:1px solid var(--rule2);white-space:pre-wrap;overflow-wrap:break-word;font:400 13.5px/1.65 'IBM Plex Mono',ui-monospace,Menlo,Consolas,monospace;color:#fff}

/* take part */
.part{border-top:1px solid var(--rule2)}
.part li{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:4px 32px;align-items:baseline;padding:22px 0;border-bottom:1px solid var(--rule)}
.part h3{font-size:21px;font-weight:600;letter-spacing:-.012em;line-height:1.25;color:#fff}
.part p{font-size:16px;color:var(--mist)}
.part .tl{display:inline-block;margin-top:12px;font-size:15.5px;overflow-wrap:anywhere}

/* foot */
.foot{padding:clamp(56px,8cqi,104px) 0 44px;border-top:1px solid var(--rule)}
.crest{display:flex;flex-wrap:wrap;align-items:flex-end;gap:28px 56px;padding-bottom:clamp(44px,6cqi,76px)}
.crest svg{display:block;flex:none;width:clamp(168px,24cqi,330px);height:auto}
.motto{font:500 clamp(15px,1.7cqi,21px)/1.35 'Cinzel',serif;letter-spacing:.16em}
.crest p + p{margin-top:8px;font-size:15px;color:var(--slate)}
.map{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:36px 32px;padding:34px 0;border-top:1px solid var(--rule2)}
.map h3{font-size:14.5px;font-weight:400;color:var(--slate)}
.map li{margin-top:12px}
.map a{font-size:15.5px;color:#fff;text-decoration:none}
.map a:hover{text-decoration:underline;text-underline-offset:5px}
.fine{padding-top:26px;border-top:1px solid var(--rule);font-size:14px;line-height:1.6;color:var(--slate)}
.fine p{max-width:60em}
.fine p + p{margin-top:10px}

@container (max-width:1319px){
.tick{stroke-dasharray:none}
}
@container (max-width:880px){
.grid{grid-template-columns:minmax(0,1fr);gap:28px}
.rail p{max-width:34em}
.plot svg{aspect-ratio:auto;height:clamp(210px,62cqi,330px)}
.hsplit{grid-template-columns:minmax(0,1fr)}
.lede{font-size:clamp(40px,12.4cqi,84px)}
.doors{grid-template-columns:repeat(2,minmax(0,1fr))}
.what{align-self:auto}
.count{margin-top:36px}
.months .m0{display:none}
.verd{grid-template-columns:minmax(0,1fr)}
.verd li{padding:22px 0;border-bottom:1px solid var(--rule)}
.map{grid-template-columns:repeat(2,minmax(0,1fr))}
}
@container (max-width:620px){
.rules li,.part li{grid-template-columns:minmax(0,1fr)}
.rules li::before{margin-bottom:6px}
.doors{grid-template-columns:minmax(0,1fr)}
.fd a{grid-template-columns:minmax(0,1fr) auto}
.fd b{grid-column:1/-1;grid-row:2}
.btn{flex:1 1 auto}
.dk thead{display:none}
.dk tr{display:grid;grid-template-columns:minmax(0,1fr) auto;padding:20px 0;border-bottom:1px solid var(--rule)}
.dk td{padding:0;border:0}
.dk .due{width:auto;align-self:end;color:var(--mist)}
.dk .prob{width:auto;grid-column:2;grid-row:1;font-size:26px}
.dk .stm{grid-column:1/-1;padding-top:12px}
.fc tr{display:grid;grid-template-columns:minmax(0,1fr) 84px 98px;border-bottom:1px solid var(--rule)}
.fc thead tr{border-bottom-color:var(--rule2)}
.fc th,.fc td{border:0;width:auto}
.fc th:nth-child(2),.fc th:nth-child(4),.fc th:nth-child(5),.fc td:nth-child(4),.fc td:nth-child(5){display:none}
.fc td{padding:0}
.fc td:first-child{grid-column:1;grid-row:1;padding:14px 12px 0 0}
.fc td.kind{grid-column:1;grid-row:2;padding:2px 12px 14px 0;font-size:14px}
.fc td:nth-child(3){grid-column:2;grid-row:1/3;align-self:center}
.fc td.b{grid-column:3;grid-row:1/3;align-self:center}
.fc th.r,.fc td.r,.fc th.b,.fc td.b{width:auto}
.fc .tag{white-space:normal;overflow-wrap:anywhere}
}
a,.btn,.door,.door span,.fd b,.tl,td{transition:color .16s var(--ease),background-color .16s var(--ease),border-color .16s var(--ease),text-decoration-color .16s var(--ease)}
@media (prefers-reduced-motion:no-preference){
html{scroll-behavior:smooth}
.sec,.band{scroll-margin-top:12px}
.hero .name,.hero .lede,.hero .dek,.hero .acts,.count{animation:rise .6s var(--ease) both}
.hero .lede{animation-delay:.05s}
.hero .dek{animation-delay:.11s}
.hero .acts{animation-delay:.17s}
.count{animation-delay:.2s}
.plot svg{animation:wipe 1.15s var(--ease) .28s both}
@keyframes rise{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:none}}
@keyframes wipe{from{clip-path:inset(-60% 102% -60% -2%)}to{clip-path:inset(-60% -2% -60% -2%)}}
}
@media print{.btn,.cursor,#seal-btn{display:none}body{background:#fff;color:#000}}
"""

JS = r"""
(function(){
'use strict';
var MON=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];
var data=document.getElementById('day-data'),plot=document.getElementById('plot');
var out=document.getElementById('day-out'),cur=document.getElementById('day-cursor');
if(data&&plot&&out&&cur){
  var d=JSON.parse(data.textContent),D=d.days,t0=Date.UTC(+d.first.slice(0,4),+d.first.slice(5,7)-1,+d.first.slice(8,10));
  var show=function(ev){
    var b=plot.getBoundingClientRect(),i=Math.floor((ev.clientX-b.left)/b.width*D.length);
    if(i<0||i>=D.length){hide();return;}
    var day=new Date(t0+i*864e5),r=D[i],n=r[0]+r[1]+r[2]+r[3];
    var s='<b>'+day.getUTCDate()+' '+MON[day.getUTCMonth()]+' '+day.getUTCFullYear()+'</b>';
    s+=n?(n+' sealed: '+r[0]+' hit, '+r[1]+' miss, '+r[2]+' open'+(r[3]?', '+r[3]+' void':'')):'nothing sealed';
    out.innerHTML=s;
    cur.style.left=((i+.5)/D.length*100)+'%';cur.style.display='block';
  };
  var hide=function(){out.textContent='';cur.style.display='none';};
  plot.addEventListener('pointermove',show);
  plot.addEventListener('pointerdown',show);
  plot.addEventListener('pointerleave',function(ev){if(ev.pointerType!=='touch')hide();});
}
var btn=document.getElementById('seal-btn'),so=document.getElementById('seal-out'),pr=document.getElementById('seal-print');
if(btn&&so&&pr){
  if(!(window.crypto&&crypto.subtle&&window.fetch)){btn.hidden=true;}
  btn.addEventListener('click',function(){
    btn.disabled=true;so.textContent='Reading ledger.json and hashing it here';
    fetch('ledger.json',{cache:'no-cache'}).then(function(r){if(!r.ok)throw new Error('http '+r.status);return r.arrayBuffer();})
    .then(function(buf){return crypto.subtle.digest('SHA-256',buf);})
    .then(function(h){
      var hex=Array.prototype.map.call(new Uint8Array(h),function(b){return('0'+b.toString(16)).slice(-2);}).join('');
      var want=pr.textContent.replace(/\s+/g,'');
      so.textContent=hex===want
        ?'Match. Your browser computed the same seal from the ledger this site is serving.'
        :'No match. Your browser computed '+hex.match(/.{8}/g).join(' ')+'. Either a newer ledger is being served than the one this page was built from, or the record changed: run the verifiers below.';
      btn.disabled=false;
    }).catch(function(){so.textContent='The ledger could not be read from here. The verifiers below read it from the repository.';btn.disabled=false;});
  });
}
})();
"""

# Small legend marks, drawn the way the chart draws each status.
def key_mark(kind):
    base = '<path d="M0 8h14" stroke="#fff" stroke-width="1"/>'
    if kind == "sealed":
        return ('<svg viewBox="0 0 14 16" aria-hidden="true">' + base +
                '<path d="M7 6.2v-5.4M7 9.8v5.4" stroke="#fff" stroke-width="8" stroke-dasharray="1.4 1"/></svg>')
    if kind == "hit":
        return ('<svg viewBox="0 0 14 16" aria-hidden="true">' + base +
                '<path d="M7 6.2v-5.4" stroke="#fff" stroke-width="8" stroke-dasharray="1.4 1"/></svg>')
    if kind == "miss":
        return ('<svg viewBox="0 0 14 16" aria-hidden="true">' + base +
                '<path d="M7 9.8v5.4" stroke="#fff" stroke-width="8" stroke-dasharray="1.4 1"/></svg>')
    if kind == "open":
        return ('<svg viewBox="0 0 14 16" aria-hidden="true">' + base +
                '<path d="M7 6.2v-5.4" stroke="rgba(255,255,255,.3)" stroke-width="8" stroke-dasharray="1.4 1"/></svg>')
    return ('<svg viewBox="0 0 14 16" aria-hidden="true">' + base +
            '<path d="M7 6.2v-5.4" stroke="rgba(255,255,255,.55)" stroke-width="3.5" stroke-dasharray="1.4 1"/></svg>')


FOOT_MAP = [
    ("The record", [("ledger.html", "Ledger"), ("kkr.html", "Daily forecasts"),
                    ("report.html", "Daily report"), ("kalibrierwarte.html", "Calibration"),
                    ("findings.html", "Findings")]),
    ("Standards and checks", [("standards.html", "Standards"), ("verify.html", "Verify"),
                              ("conformance.html", "Conformance"),
                              ("register.html", "Conformance register")]),
    ("The desk", [("about.html", "About"), ("health.html", "Desk health"),
                  ("instruments.html", "All instruments")]),
    ("Source and terms", [("https://github.com/OccultusTheoretician/netz/blob/main/LICENSE", "License"),
               ("terms.html", "Terms"), ("privacy.html", "Privacy"),
               ("https://github.com/OccultusTheoretician/netz", "GitHub"),
               ("https://github.com/OccultusTheoretician/voidsection", "VoidSection")]),
]

DESC = ("Forecasts sealed before their outcomes, adjudicated blind, scored on a "
        "record that keeps its own misses.")


def render(m, nav_html, adopted):
    c = m["counts"]
    ch = chart(m)
    asof = m["asof"]
    asof_h = (dmy(asof[:10]) + ", " + asof[11:16] + " UTC") if len(asof) >= 16 else dmy(m["today"])
    asof_iso = (asof[:10] + " " + asof[11:16] + "Z") if len(asof) >= 16 else m["today"]
    label = (f"Each day's sealed forecasts from {m['first']} to {m['today']}: "
             f"{num(c['hit'])} hits above the line, {num(c['miss'])} misses below it, "
             f"{num(c['open'])} still open, {num(c['void'])} void")
    months = "".join(
        f'<span{" class=m0" if (k == 0 and ch["crowded"]) else ""} '
        f'style="left:{r2(i / m["n_days"] * 100)}%">{name}</span>'
        for k, (i, name) in enumerate(ch["months"]))
    day_data = json.dumps({"first": m["first"], "days": m["D"]}, separators=(",", ":"))

    fd = m["findings"]
    small_hm = (f'<small>{key_mark("hit")}{num(c["hit"])} hit{key_mark("miss")}{num(c["miss"])} miss</small>')
    crow = [
        (key_mark("sealed"), "Forecasts sealed", "", m["n"]),
        ("<i></i>", "Adjudicated", small_hm, c["hit"] + c["miss"]),
        (key_mark("open"), "Still open", "", c["open"]),
        (key_mark("void"), "Voided", "", c["void"]),
        ("<i></i>", "Forecasters on record",
         f'<small>{num(m["n_baselines"])} {"control arm" if m["n_baselines"] == 1 else "control arms"}</small>'
         if m["n_baselines"] else "", m["n_forecasters"]),
    ]
    if fd:
        crow.append(("<i></i>", "Findings issued", "<small>against the desk itself</small>", fd["n"]))
    count = "".join(
        f'<div><dt>{mk}<span>{lab}{sm}</span></dt><dd class="num">{num(v)}</dd></div>'
        for mk, lab, sm, v in crow)

    fd_sec = ""
    if fd:
        items = "".join(
            f'<li><a href="findings.html#{esc(x["id"])}"><span class="fn">{esc(x["n"])}</span>'
            f'<b>{esc(x["title"])}</b><time datetime="{esc(x["date"])}">{dmy(x["date"])}</time></a></li>'
            for x in fd["latest"])
        fd_sec = f"""<section class="sec" id="findings">
<div class="wrap grid">
<div class="rail"><h2>The findings</h2>
<p>{esc(fd["dek"])}</p>
<a class="tl" href="findings.html">All {num(fd["n"])} findings</a></div>
<ol class="fd">{items}</ol>
</div>
</section>

"""

    dk = "".join(
        f'<tr><td class="due num">{dm(r["dl"])}</td>'
        f'<td class="stm"><p>{esc(r["st"])}</p>'
        f'<span><span class="mono" translate="no">{esc(r["i"])}</span>, sealed {dm(r["d"])} by '
        f'<span class="mono" translate="no">{esc(r["a"])}</span></span></td>'
        f'<td class="prob r num">{r["p"]}<small>%</small></td></tr>'
        for r in m["docket"])

    rows = m["top"] + m["under"]
    fc = "".join(
        f'<tr><td><span class="mono tag" translate="no">{esc(a["tag"])}</span></td>'
        f'<td class="kind">{esc(kind_of(a["tag"]))}</td>'
        f'<td class="r num">{num(a["n"])}</td><td class="r num">{num(a["h"])}</td>'
        f'<td class="r num">{num(a["n"] - a["h"])}</td>'
        + (f'<td class="r b num">{a["sq"] / a["n"]:.3f}</td>' if a["n"] >= FLOOR
           else f'<td class="r b quiet">noise, n&lt;{FLOOR}</td>')
        + '</tr>'
        for a in rows)
    n_top = len(m["top"])
    words = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five"}
    fc_note = (f'{len(rows)} of {m["n_forecasters"]} forecasters shown: the '
               f'{words.get(n_top, n_top)} with the most resolved rows'
               + (", and one still under the floor." if m["under"] else "."))

    verd = "".join(
        f'<li><span class="chip {"hit" if r["s"] == "hit" else "miss"}">'
        f'{"Hit" if r["s"] == "hit" else "Miss"} at {r["p"]}%</span>'
        f'<p>{esc(clip(r["st"], 150))}</p>'
        f'<span class="mono" translate="no">{esc(r["i"])}</span></li>'
        for r in m["verdicts"])

    seal = " ".join(m["seal"][i:i + 8] for i in range(0, 64, 8))

    foot_map = "".join(
        f'<div><h3>{esc(t)}</h3><ul>'
        + "".join(f'<li><a href="{esc(h)}">{esc(x)}</a></li>' for h, x in links)
        + '</ul></div>'
        for t, links in FOOT_MAP)

    crow_big = navgen.CROW.replace(' class="ng-crow"', "")
    head = f"""<!doctype html>
<!-- HOME-2026-12-10c. This page is a build product: homegen.py writes it at every publish from docs/ledger.json, the same file whose seal it prints. No figure on it waits for a script. Layout and the lines new to the page were drafted by the desk's assistant (claude-fable-5-2) under the operator's direction on 2026-12-10; {adopted} -->
<html lang="en"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Retro-Prescient Audit &mdash; NebelKr&auml;he</title>
<meta name="description" content="{DESC}">
<link rel="canonical" href="https://retroprescientaudit.com/">
<meta name="theme-color" content="#000000">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Retro-Prescient Audit">
<meta property="og:title" content="Retro-Prescient Audit &mdash; NebelKr&auml;he">
<meta property="og:description" content="{DESC}">
<meta property="og:url" content="https://retroprescientaudit.com/">
<meta property="og:image" content="https://retroprescientaudit.com/og_nebelkraehe.png">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"WebSite","name":"Retro-Prescient Audit","alternateName":"NebelKr\\u00e4he","url":"https://retroprescientaudit.com/","description":"{DESC}"}}</script>
{navgen.ICON_LINKS}
<link rel="preload" as="font" type="font/woff2" href="fonts/InterTight-600-latin.woff2" crossorigin>
<link rel="stylesheet" href="fonts/fonts.css{navgen.asset_version("fonts/fonts.css")}">
<style>{CSS}</style>
</head>
<body>
{nav_html}
<div class="page">
<main>
"""
    body = f"""<section class="hero">
<div class="wrap hsplit">
<div>
<h1 class="name">Retro-Prescient Audit<sup>&trade;</sup></h1>
<p class="lede">Audit the Future</p>
<p class="dek">Forecasts sealed before their outcomes, adjudicated blind, and scored on a record that keeps its own misses.</p>
<div class="acts"><a class="btn solid" href="ledger.html">Read the record</a><a class="btn" href="verify.html">Run the check</a><span class="test">Under public test, not a validated instrument.</span></div>
</div>
<aside class="count" aria-label="The record, counted">
<p>Record as of <time datetime="{esc(asof)}">{asof_h}</time>, day {m['n_days']}.</p>
<dl>{count}</dl>
</aside>
</div>
<figure class="strip" aria-labelledby="cap">
<div class="plot" id="plot" style="--ratio:{ch['ratio']}">
<svg viewBox="0 0 {ch['W']} {ch['H']}" preserveAspectRatio="none" role="img" aria-label="{esc(label)}">
<path class="tick k-open" stroke-width="{r2(TICK_W)}" d="{ch['open']}"/>
<path class="tick k-void" stroke-width="{r2(VOID_W)}" d="{ch['void']}"/>
<path class="tick k-hit" stroke-width="{r2(TICK_W)}" d="{ch['hit']}"/>
<path class="tick k-miss" stroke-width="{r2(TICK_W)}" d="{ch['miss']}"/>
<path class="k-line" d="M0 {ch['y0']}H{ch['W']}"/>
</svg>
<div class="cursor" id="day-cursor"></div>
</div>
<div class="months" aria-hidden="true">{months}</div>
<div class="wrap">
<p class="readout" id="day-out" aria-live="polite"></p>
<p class="cap" id="cap">Each day's forecasts, stacked on the day they were sealed. Above the line, the hits. Below it, the misses, in the same ink. The fog over both is everything still open. The thin spike in mid-September is 64 rows voided after a lane was pasted twice: printed, not tidied.</p>
</div>
</figure>
</section>

<section class="band" id="why">
<div class="wrap">
<p class="claim">Most prediction claims are told after the fact, from memory, by the person who benefits from the telling. The audit removes every one of those outs.</p>
</div>
</section>

<section class="sec" id="start">
<div class="wrap">
<div class="grid">
<div class="rail"><h2>Start here</h2></div>
<p class="what">A method for telling foresight from arithmetic. The name of the method is Retro-Prescient Audit. The desk is where it is run in public, on its own forecasts.</p>
</div>
<div class="doors">
<a class="door" href="ledger.html"><b>Read the record</b><span>Every forecast the desk has sealed, open and resolved, hits and misses alike.</span></a>
<a class="door" href="verify.html"><b>Run the check</b><span>Two reference verifiers return a verdict on the whole record from the public files. No account, no trust in the publisher.</span></a>
<a class="door" href="findings.html"><b>Read the findings</b><span>The desk's printed defects: findings against its own machinery and output.</span></a>
<a class="door" href="about.html"><b>About the desk</b><span>What the desk is, what it is not, and how to check its record without trusting whoever keeps it.</span></a>
</div>
</div>
</section>

<section class="sec" id="method">
<div class="wrap grid">
<div class="rail"><h2>The method</h2>
<a class="tl" href="https://github.com/OccultusTheoretician/netz/blob/main/RETRO_PRESCIENT_AUDIT.md">The sealed definition</a></div>
<ol class="rules">
<li><h3>Sealed before the outcome.</h3><p>Every projection is hashed into a commitment the day it is issued.</p></li>
<li><h3>Falsifiable as written.</h3><p>A stranger reading only the statement must be able to say happened or didn't.</p></li>
<li><h3>Blind adjudication.</h3><p>The adjudicator sees neither forecaster nor stated probability, must cite evidence, and may return ambiguous.</p></li>
<li><h3>The record keeps its misses.</h3><p>Hits and misses publish together, permanently.</p></li>
<li><h3>Under thirty resolutions, the score is noise.</h3><p>The ledger says so on its own face until the record is deep enough to mean something.</p></li>
</ol>
</div>
</section>

<section class="sec" id="record">
<div class="wrap grid">
<div class="rail"><h2>The record</h2>
<p>Each forecaster is scored on its own claims. No pooled score exists (RPAS 5.04). Under thirty resolved, a score prints as noise.</p></div>
<div>
<table class="fc">
<thead><tr><th scope="col">Forecaster</th><th scope="col">Kind</th><th scope="col" class="r">Resolved</th><th scope="col" class="r">Hit</th><th scope="col" class="r">Miss</th><th scope="col" class="r b">Brier</th></tr></thead>
<tbody>{fc}</tbody>
</table>
<p class="note">{fc_note}</p>
<p class="more"><a class="tl" href="kalibrierwarte.html">Every forecaster</a></p>
<h3 class="sub">Latest verdicts</h3>
<ul class="verd">{verd}</ul>
<p class="more"><a class="tl" href="ledger.html">Every verdict, permanently</a></p>
</div>
</div>
</section>

{fd_sec}<section class="sec" id="docket">
<div class="wrap grid">
<div class="rail"><h2>The docket</h2>
<p>{num(c['open'])} open. {num(m['soon'])} come due in the next fourteen days. {num(m['late'])} are past deadline and await a verdict.</p></div>
<div>
<table class="dk">
<caption class="note" style="caption-side:bottom;text-align:left">Next to come due: the nearest deadline in each subject area.</caption>
<thead><tr><th scope="col">Due</th><th scope="col">Forecast</th><th scope="col" class="r">Stated</th></tr></thead>
<tbody>{dk}</tbody>
</table>
<p class="more"><a class="tl" href="kkr.html">The full docket</a></p>
</div>
</div>
</section>

<section class="sec" id="check">
<div class="wrap grid">
<div class="rail"><h2>The check</h2>
<p>Don't take the desk's word. A NONCONFORMANT verdict against this desk publishes like any other finding.</p>
<a class="tl" href="verify.html">Verify page</a></div>
<div>
<div class="seal">
<h3>Commitment seal, SHA-256 of ledger.json</h3>
<p class="hash mono" id="seal-print" translate="no">{seal}</p>
<p class="quiet">Ledger as of {asof_iso}. Editing, softening, or deleting a forecast breaks the seal for the entire set.</p>
<button class="btn" id="seal-btn" type="button">Recompute it in your browser</button>
<p id="seal-out" aria-live="polite"></p>
</div>
<div class="cmd">
<h3>Two reference verifiers. Python standard library, no account.</h3>
<pre translate="no">python rpas_verify.py https://raw.githubusercontent.com/<wbr>OccultusTheoretician/<wbr>netz/<wbr>main/<wbr>docs/<wbr>ledger.json</pre>
<pre translate="no">python knp_verify.py https://raw.githubusercontent.com/<wbr>OccultusTheoretician/<wbr>netz/<wbr>main/<wbr>docs/<wbr>kalls_hashlog.json</pre>
</div>
</div>
</div>
</section>

<section class="sec" id="part">
<div class="wrap grid">
<div class="rail"><h2>Take part</h2></div>
<ul class="part">
<li><h3>Seal a call of your own.</h3><div><p>Sealed under the same standards, misses kept under your name.</p><a class="tl" href="https://github.com/OccultusTheoretician/netz/issues/new?template=guest_kall.yml">Seal a guest call</a></div></li>
<li><h3>Adopt the standard.</h3><div><p>Parties on the record with a conformance statement.</p><a class="tl" href="register.html">The register</a></div></li>
<li><h3>Write to the desk.</h3><div><p>Corrections, findings against the desk, and questions about the standards.</p><a class="tl" href="mailto:audit@retroprescientaudit.com" translate="no">audit@retroprescientaudit.com</a></div></li>
</ul>
</div>
</section>
</main>

<footer class="foot">
<div class="wrap">
<div class="crest">{crow_big}<div><p class="motto" lang="de" translate="no">DIE KR&Auml;HE SIEHT DURCH DEN NEBEL</p><p>The crow sees through the fog.</p></div></div>
<div class="map">{foot_map}</div>
<div class="fine">
<p>Machine-collated open sources. Deterministic grading. Model-drafted synthesis under citation audit. Resolution and publication are the operator's. Nothing classified or privileged.</p>
<p>&copy; 2026 NebelKr&auml;he. Retro-Prescient Audit&trade;: name first used in dated commit history, anchored by an OpenTimestamps receipt.</p>
</div>
</div>
</footer>
</div>
<script type="application/json" id="day-data">{day_data}</script>
<script>{JS}</script>
</body></html>
"""
    return head + body


ADOPTED_DRAFT = ("DRAFT, not yet read and adopted by the operator.")


def build(adopted=None):
    rec = read_record()
    m = compute(rec)
    manifest = navgen.load_manifest()
    navgen.render_nav.titles = navgen.load_titles()
    navgen.render_nav.health = navgen.load_health()
    nav_html = navgen.render_nav(manifest, "index.html")
    return render(m, nav_html, adopted or ADOPTED_LINE), m


# The landing patch replaces this line with the dated adoption it records.
ADOPTED_LINE = "read and adopted by the operator on 2026-12-10."


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true",
                    help="read-only: exit 1 if docs/index.html differs from the build")
    ap.add_argument("--strict", action="store_true",
                    help="exit 1 when the page cannot be built")
    ap.add_argument("--out", metavar="FILE", help="write somewhere else (a preview)")
    a = ap.parse_args()
    out = Path(a.out) if a.out else OUT
    try:
        page, m = build()
    except Exception as ex:  # fail-soft: the record's publish never waits on this page
        why = str(ex).encode("ascii", "replace").decode("ascii")[:160]
        print(f"HOME - NOT BUILT ({type(ex).__name__}: {why}). "
              f"{OUT.name} on disk is unchanged and is what a publish would serve.")
        return 1 if (a.strict or a.check) else 0
    have = out.read_text(encoding="utf-8") if out.exists() else ""
    c = m["counts"]
    line = (f"record as of {m['asof'] or m['today']}, {num(m['n'])} sealed, "
            f"{num(c['hit'])} hit, {num(c['miss'])} miss, {num(c['open'])} open, "
            f"{num(c['void'])} void, seal {m['seal'][:16]}")
    if a.check:
        if have != page:
            print(f"HOME - DRIFT: {out.name} is not the build of this ledger ({line})")
            return 1
        print(f"HOME - current: {line}")
        return 0
    if have == page:
        print(f"HOME - already current: {line}")
        return 0
    out.write_text(page, encoding="utf-8")
    print(f"HOME - built {out.name}: {line}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
