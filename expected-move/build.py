#!/usr/bin/env python3
"""Build the weekly expected-move page from Dealer Edge captures.

Usage:
    python3 expected-move/build.py                    # newest capture -> expected-move.html
    python3 expected-move/build.py 2026-10-16         # a specific capture date

Reads  data/dealer-edge/dealer-edge-YYYY-MM-DD.json
Writes expected-move.html at the repo root.

Charts: SPX (SPX/SPY blended, index points), SPY (standalone, dollars),
QQQ (standalone). Days already closed in the target week show actual closes;
remaining days are projected.
"""
import datetime as dt
import glob
import json
import os
import statistics as st
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data", "dealer-edge")
OUT = os.path.join(ROOT, "expected-move.html")

# ---------------------------------------------------------------- data access

def load(date=None):
    files = sorted(glob.glob(os.path.join(DATA, "dealer-edge-*.json")))
    if not files:
        sys.exit("no dealer-edge captures found in %s" % DATA)
    if date:
        hit = [f for f in files if date in f]
        if not hit:
            sys.exit("no capture for %s" % date)
        files = files[: files.index(hit[0]) + 1]
    return files


def series(files, ticker):
    out = []
    for f in files:
        d = json.load(open(f))
        r = next((x for x in d["rows"] if x["t"] == ticker), None)
        if r:
            out.append((os.path.basename(f)[12:22], r))
    return out

# ------------------------------------------------------------------- engine

def sigma(ser):
    """Mean absolute close-to-close move over the last 4 sessions."""
    sp = [r["spot"] for _, r in ser][-5:]
    return st.mean([abs(sp[i + 1] - sp[i]) for i in range(len(sp) - 1)]) if len(sp) > 1 else 0.0


# NYSE closures and early closes (1 pm ET). An early close counts as half a
# session of movement. Extend this list each year.
HOLIDAYS = {"2026-11-26", "2026-12-25", "2027-01-01", "2027-01-18", "2027-02-15",
            "2027-03-26", "2027-05-31", "2027-06-18", "2027-07-05", "2027-09-06",
            "2027-11-25", "2027-12-24"}
HALF_DAYS = {"2026-11-27", "2026-12-24", "2027-11-26"}
Z_RANGE = 1.28      # whisker: about 3 closes in 4 landed inside when tested
Z_BODY = 0.50       # filled box: the middle of that range


def vol_pct(ser):
    """Typical one-session move, in percent of price.

    The larger of the 4-session and 10-session mean absolute close-to-close move,
    times 1.25 (mean absolute -> standard deviation). A gap of several sessions
    between captures is scaled back to one session by the square root of the gap.
    Tested over every capture from 18 Sep to 13 Nov 2026 (273 cases, 1 to 5
    sessions ahead) this beat the corridor-based width on every measure; the
    corridor between the walls had no relation to the size of the next move.
    """
    moves = []
    for (d0, r0), (d1, r1) in zip(ser[:-1], ser[1:]):
        a, b = dt.date.fromisoformat(d0), dt.date.fromisoformat(d1)
        gap = max(1, sum(1 for i in range(1, (b - a).days + 1)
                         if (a + dt.timedelta(days=i)).weekday() < 5))
        moves.append(abs(r1["spot"] / r0["spot"] - 1) * 100 / gap ** 0.5)
    if not moves:
        return 0.0
    return 1.25 * max(st.mean(moves[-4:]), st.mean(moves[-10:]))


def vex_weight(ser):
    """Week-level amplitude from the |VEX| ratio.

    A sign flip in net vol exposure is a regime signal, not an amplitude one,
    so take magnitude for the width and report the flip separately. Guards the
    square root against the negative readings that do occur in the captures.
    """
    v = [r["netVexM"] for _, r in ser]
    if len(v) < 2:
        return 1.0, False
    cur, prior = v[-1], st.mean([abs(x) for x in v[-5:-1]])
    flip = cur < 0
    if prior <= 0:
        return 1.0, flip
    return max(0.85, min(1.35, (abs(cur) / prior) ** 0.5)), flip


def damping(r):
    g = r["gexstr"]
    if g >= 4 and r["putwall"] <= r["spot"] <= r["callwall"]:
        f = 0.90
    elif g <= 2:
        f = 1.35
    else:
        f = 1.00
    if r["buydip"] is None or r["netK"] < -100:
        f *= 1.25
    return f


def directions(ser, gexstr, pin, spot):
    """Only one direction call survived testing, so only that one is made.

    With positioning strength 4 or 5 the next session reversed the last move
    21 times in 28 (18 Sep to 13 Nov 2026; 21 in 33 by 21 Dec). Nothing else beat a coin flip: the
    old rules scored 38 of 93, moving toward the pin 46 of 102, the bias label
    47 of 102. So the first projected day gets a call only at strength 4+, and
    every other day is left neutral.
    """
    base = ["flat"] * 5
    sp = [r["spot"] for _, r in ser]
    if gexstr >= 4 and len(sp) >= 2 and sp[-1] != sp[-2]:
        base[0] = "down" if sp[-1] > sp[-2] else "up"
    return base


def lean_directions(ser, gexstr, pin, spot):
    """The pre-15 Nov candle-colour rules, kept for the second (lean) chart only.

    Strength 4+ alternates from up; strength 2 or less follows the pin's move over
    the last 4 captures, with the midweek day turned toward the pin when it sits
    on the far side of price; strength 3 alternates, tilted to the pin's move.
    Tested 18 Sep - 13 Nov 2026 these called the next session 38 times in 93.
    """
    pins = [r["pin"] for _, r in ser][-4:]
    falling = len(pins) >= 2 and pins[-1] < pins[0]
    if gexstr >= 4:
        base = ["up", "down", "up", "down", "up"]
    elif gexstr <= 2:
        base = ["down"] * 5 if falling else ["up"] * 5
        if (pin > spot) == falling:
            base[2] = "up" if falling else "down"
    else:
        base = ["down", "up", "down", "up", "down"] if falling else ["up", "down", "up", "down", "up"]
    return base


def lean_copy(d):
    """The same chart object with the old candle colours on the projected days."""
    lean, n, days = d["lean"], 0, []
    for x in d["days"]:
        x = dict(x)
        if not x.get("actual") and not x.get("holiday"):
            x["dir"] = lean[n]
            n += 1
        days.append(x)
    return dict(d, days=days)


def headline(tick, lv, spot, cont, buydip_null, ser, vexflip):
    pins = [r["pin"] for _, r in ser][-4:]
    ceils = [r["callwall"] for _, r in ser][-4:]
    gap_floor = spot - lv["putwall"]
    if cont < 1.0:
        return "The pin is too thin to hold."
    if spot < lv["putwall"]:
        return "The floor broke."
    if spot > lv["callwall"]:
        return "Above the ceiling — no cap left."
    if abs(lv["putwall"] - lv["brk"]) < 1e-9 and gap_floor <= 0.10 * (lv["callwall"] - lv["putwall"]):
        return "The floor and the trapdoor are the same line."
    if buydip_null:
        return "No bid underneath."
    if len(ceils) >= 3 and ceils[-1] < ceils[-2] < ceils[-3]:
        return "The ceiling keeps stepping down."
    if len(pins) >= 3 and pins[-1] > pins[-2] > pins[-3]:
        return "The corridor is lifting."
    gexstr = ser[-1][1]["gexstr"]
    # Spot resting on the put wall with no strength behind it is not a pin regime.
    if gexstr <= 2 and abs(spot - lv["putwall"]) <= 0.003 * spot:
        return "Standing on the floor."
    # The benign default only applies when the book actually has strength and
    # spot is above the bias boundary; otherwise say what is true instead.
    if gexstr <= 2 or spot < lv["flip"]:
        return "Under the pivot, nothing holding it."
    return "The pin's still in charge."


def pin_pull(row):
    """The pin only pulls price when the book is not short and has strength.

    Scored 12-30 Oct: with bias short and strength at the bottom of the scale the
    pin sat above spot every week and acted as a ceiling; centring toward it
    leaned the band up 9 of 9 times while the market fell 9 of 9.
    """
    return row["bias"] != "short" and row["gexstr"] >= 3


def project(lv, spot, sig, vw, dirs, dp, dampf, nobid, n_done, opex_friday=True, pull=True,
            vol=None, monday=None, centre=None):
    """Ranges centred on the last close, widening with the square root of time.

    vol is the typical one-session move in percent (vol_pct). The walls are
    drawn on the chart but no longer cut the range: clipping at them took the
    share of closes landing inside from about 70% to 33% in testing.
    dampf, vw, nobid and pull are kept for the callers and no longer used.
    """
    C = lv["callwall"] - lv["putwall"]
    if vol is None:
        vol = (sig * 1.25 / spot * 100) if spot else 0.0
    one_day = vol / 100 * spot
    c0 = spot if centre is None else centre
    days, k, n = [], 0.0, 0
    for i in range(n_done, 5):
        name = ["MON", "TUE", "WED", "THU", "FRI"][i]
        iso = (monday + dt.timedelta(days=i)).isoformat() if monday else ""
        if iso in HOLIDAYS:
            days.append(dict(d=name, holiday=1))
            continue
        half = iso in HALF_DAYS
        k += 0.5 if half else 1.0
        h = Z_RANGE * one_day * k ** 0.5
        b = Z_BODY * one_day * k ** 0.5
        days.append(dict(d=name, half=1 if half else 0,
                         lo=round(c0 - h, dp), hi=round(c0 + h, dp),
                         bodyLo=round(c0 - b, dp), bodyHi=round(c0 + b, dp),
                         dir=dirs[n], carry=round(c0, dp)))
        n += 1
    live = [x for x in days if not x.get("holiday")]
    meta = dict(C=round(C, 2), sigma=round(sig, 2), vol_pct=round(vol, 3),
                one_day=round(one_day, 2), floored=False, onfloor=False,
                cont=round(C / sig, 2) if sig else None, pull=False,
                floor_inside=bool(live) and lv["putwall"] > live[0]["lo"],
                ceil_inside=bool(live) and lv["callwall"] < live[0]["hi"],
                holidays=[x["d"] for x in days if x.get("holiday")],
                half_days=[x["d"] for x in live if x.get("half")])
    return days, meta

# ------------------------------------------------------------------ renderer

W, H = 760, 680
PX0, PX1, AXR = 12, 748, 96
CL, CR, T, B, DAYY = 150, 736, 88, 536, 648
GUT = 140           # right gutter for level labels, kept clear of the day columns
BW = 74             # day box width
G, RD, A, M = "#3ddc84", "#ef5350", "#e8c14a", "#6a6a75"
STEPS = [0.25, 0.5, 1, 2, 2.5, 5, 10, 20, 25, 50, 100]
CHW = 0.60          # JetBrains Mono advance width per em


def tw(s, fs, ls=0):
    """Rendered text width; HTML entities count as one glyph."""
    n = len(s.replace("&#8594;", "X").replace("&#183;", "X").replace("&#215;", "X"))
    return n * fs * CHW + n * ls


def svg(d):
    dp = d["dp"]
    f = lambda v: ("%%.%df" % dp) % v if dp else str(round(v))
    proj = [x for x in d["days"] if not x.get("actual") and not x.get("holiday")]
    acts = [x["close"] for x in d["days"] if x.get("actual")]
    lo0 = min([x["lo"] for x in proj] + acts + [d["putwall"], d["brk"]])
    hi0 = max([x["hi"] for x in proj] + acts + [d["callwall"]])
    sp = hi0 - lo0
    rl, rh = lo0 - sp * .20, hi0 + sp * .20
    step = next((s for s in STEPS if (rh - rl) / s <= 7), 100)
    y0, y1 = (rl // step) * step, -((-rh) // step) * step
    Y = lambda v: B - (v - y0) / (y1 - y0) * (B - T)
    n = len(d["days"])
    cw = (CR - GUT - CL) / n
    CX = lambda i: CL + cw * (i + .5)
    sg = lambda v: ("+" if v >= d["spot"] else "") + "%.2f%%" % ((v / d["spot"] - 1) * 100)

    o = ['<svg viewBox="0 0 %d %d" width="100%%" role="img" aria-label="%s: projected daily '
         'high and low bands against the ceiling, floor and breakdown levels">' % (W, H, d["ticker"])]
    o.append('<rect x="%d" y="44" width="%d" height="568" rx="14" fill="#0e0e11" stroke="#1d1d22"/>'
             % (PX0, PX1 - PX0))
    v = y0
    while v <= y1 + 1e-9:
        o.append('<line x1="104" y1="%.1f" x2="%d" y2="%.1f" stroke="#18181c"/>'
                 '<text x="%d" y="%.1f" text-anchor="end" fill="%s" font-size="20">%s</text>'
                 % (Y(v), CR + 4, Y(v), AXR, Y(v) + 7, M, f(v)))
        v += step

    boxes, dm, arrows = [], [], []
    for i, p in enumerate(d["days"]):
        x = CX(i)
        if p.get("holiday"):
            dm.append('<rect x="%.1f" y="52" width="%.1f" height="%.1f" fill="#ffffff" opacity=".022"/>'
                      '<text x="%.1f" y="%d" text-anchor="middle" fill="#5d5d66" font-size="15" '
                      'letter-spacing="1">CLOSED</text>'
                      % (CL + cw * i, cw, DAYY - 30, x, DAYY + 22))
            dm.append('<text x="%.1f" y="%d" text-anchor="middle" fill="#5d5d66" font-size="24" '
                      'font-weight="700" letter-spacing="2">%s</text>' % (x, DAYY, p["d"]))
            continue
        if p.get("actual"):
            cy, pc = Y(p["close"]), p["pct"]
            col = G if pc >= 0 else RD
            dm.append('<rect x="%.1f" y="52" width="%.1f" height="%.1f" fill="#ffffff" opacity=".022"/>'
                      '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="4" opacity=".85"/>'
                      '<circle cx="%.1f" cy="%.1f" r="7" fill="%s" opacity=".85"/>'
                      % (CL + cw * i, cw, DAYY - 30, x - 34, cy, x + 34, cy, col, x, cy, col))
            vy, py = cy - 30, cy + 32
            for s_, yy, fs in ((f(p["close"]), vy, 24), ("%+.2f%%" % pc, py, 19)):
                ww = tw(s_, fs)
                boxes.append((x - ww / 2, yy - fs * .78, x + ww / 2, yy + fs * .26))
            dm.append('<text x="%.1f" y="%.1f" text-anchor="middle" fill="%s" font-size="24" font-weight="700">%s</text>'
                      '<text x="%.1f" y="%.1f" text-anchor="middle" fill="%s" font-size="19" opacity=".8">%+.2f%%</text>'
                      % (x, vy, col, f(p["close"]), x, py, col, pc))
            dm.append('<text x="%.1f" y="%d" text-anchor="middle" fill="#5d5d66" font-size="24" '
                      'font-weight="700" letter-spacing="2">%s</text>' % (x, DAYY, p["d"]))
            continue
        up = p["dir"] == "up"
        flat = p["dir"] == "flat"
        c = "#7d8794" if flat else (G if up else RD)
        hv, hp = Y(p["hi"]) - 38, Y(p["hi"]) - 16
        lv_, lp = Y(p["lo"]) + 34, Y(p["lo"]) + 56
        for s_, yy, fs in ((f(p["hi"]), hv, 22), (sg(p["hi"]), hp, 17),
                           (f(p["lo"]), lv_, 22), (sg(p["lo"]), lp, 17)):
            ww = tw(s_, fs)
            boxes.append((x - ww / 2, yy - fs * .78, x + ww / 2, yy + fs * .26))
        dm.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#4a4a52" stroke-width="2"/>'
                  '<rect x="%.1f" y="%.1f" width="38" height="5" fill="%s"/>'
                  '<rect x="%.1f" y="%.1f" width="38" height="5" fill="%s"/>'
                  % (x, Y(p["hi"]), x, Y(p["lo"]), x - 19, Y(p["hi"]) - 2.5, G, x - 19, Y(p["lo"]) - 2.5, RD))
        dm.append('<text x="%.1f" y="%.1f" text-anchor="middle" fill="%s" font-size="22" font-weight="700">%s</text>'
                  '<text x="%.1f" y="%.1f" text-anchor="middle" fill="%s" font-size="17">%s</text>'
                  '<text x="%.1f" y="%.1f" text-anchor="middle" fill="%s" font-size="22" font-weight="700">%s</text>'
                  '<text x="%.1f" y="%.1f" text-anchor="middle" fill="%s" font-size="17">%s</text>'
                  % (x, hv, G, f(p["hi"]), x, hp, G, sg(p["hi"]),
                     x, lv_, RD, f(p["lo"]), x, lp, RD, sg(p["lo"])))
        by = Y(p["bodyHi"])
        bh = max(Y(p["bodyLo"]) - by, 18)
        dm.append('<rect x="%.1f" y="%.1f" width="%d" height="%.1f" rx="7" fill="%s" fill-opacity=".72" '
                  'stroke="%s" stroke-width="2.5"/>'
                  % (x - BW / 2, by, BW, bh, c, c))
        if not flat:
            # drawn last (see end of svg) so level lines and label backings never cover it
            cy = by + bh / 2
            arrows.append('<circle cx="%.1f" cy="%.1f" r="17" fill="%s" stroke="#0b0b0d" stroke-width="2.5"/>'
                          % (x, cy, c)
                          + ('<path d="M%.1f %.1f l11 -15 l11 15 z" fill="#0b0b0d"/>' % (x - 11, cy + 7) if up
                             else '<path d="M%.1f %.1f l11 15 l11 -15 z" fill="#0b0b0d"/>' % (x - 11, cy - 7)))
        dm.append('<text x="%.1f" y="%d" text-anchor="middle" fill="#c8c8d0" font-size="24" '
                  'font-weight="700" letter-spacing="2">%s</text>' % (x, DAYY, p["d"]))
        if p.get("half"):
            dm.append('<text x="%.1f" y="%d" text-anchor="middle" fill="#8a8a94" font-size="15" '
                      'letter-spacing="1">1PM CLOSE</text>' % (x, DAYY + 22))
    o += dm

    # level labels: de-collide vertically, then dodge the day text
    FS, LS = 16, 0
    # The spot level is carried by the dashed line and the NOW pill at the left;
    # it needs no gutter label of its own.
    sep_pin = abs(d["callwall"] - d["pin"]) / d["spot"] >= .0015
    marks = [(d["callwall"], "CEILING" if sep_pin else "CEILING / PIN", RD, 0),
             (d["putwall"], "FLOOR", G, 0), (d["brk"], "BREAKDOWN", M, 2)]
    if sep_pin:
        marks.insert(1, (d["pin"], "PIN", A, 0))
    marks.sort(key=lambda m: -m[0])
    ys = [Y(m[0]) for m in marks]
    for i in range(1, len(ys)):
        if ys[i] - ys[i - 1] < 24:
            ys[i] = ys[i - 1] + 24
    shift = max(0, ys[-1] - (B + 58))
    ys = [y - shift for y in ys]
    widths = [tw(m[1], FS, LS) + 10 for m in marks]

    def clash(j, y):
        bx = (CR - widths[j], y - 11, CR + 2, y + 11)
        for b in boxes:
            if not (bx[2] < b[0] or bx[0] > b[2] or bx[3] < b[1] or bx[1] > b[3]):
                return True
        for k, yk in enumerate(ys):
            if k != j and abs(yk - y) < 24:
                return True
        return y < T - 28 or y > B + 58
    for j in range(len(ys)):
        if clash(j, ys[j]):
            for off in [o_ * s_ for o_ in range(6, 120, 6) for s_ in (-1, 1)]:
                if not clash(j, ys[j] + off):
                    ys[j] += off
                    break
    for (val, lab, col, kind), ya in zip(marks, ys):
        yt = Y(val)
        ww = tw(lab, FS, LS) + 10
        x0 = CR - ww
        dash = ' stroke-dasharray="4 5"' if kind == 2 else (' stroke-dasharray="7 6"' if kind == 1 else "")
        # level lines stop at the gutter so they never run through a label
        o.append('<line x1="104" y1="%.1f" x2="%d" y2="%.1f" stroke="%s" stroke-width="1.4" opacity=".65"%s/>'
                 % (yt, CR - GUT + 4, yt, col, dash))
        if abs(ya - yt) > 2:
            o.append('<path d="M%.1f %.1f L%.1f %.1f" stroke="%s" stroke-width="1.2" opacity=".5" fill="none"/>'
                     '<path d="M%.1f %.1f L%.1f %.1f L104 %.1f" stroke="%s" stroke-width="1" opacity=".3" fill="none"/>'
                     % (x0 - 10, ya, x0 - 2, ya, col, x0 - 10, ya, CR - GUT + 4, yt, yt, col))
        o.append('<rect x="%.1f" y="%.1f" width="%.1f" height="22" rx="4" fill="#0b0b0d"/>'
                 '<text x="%d" y="%.1f" text-anchor="end" fill="%s" font-size="%d" letter-spacing="%s">%s</text>'
                 % (x0, ya - 11, ww + 4, CR, ya + 5, col, FS, LS, lab))

    nl = "NOW %s" % f(d["spot"])
    nw = tw(nl, 19) + 26
    ny = Y(d["spot"])
    # dashed spot line, previously drawn as part of the (now removed) gutter mark
    o.append('<line x1="104" y1="%.1f" x2="%d" y2="%.1f" stroke="%s" stroke-width="1.4" '
             'opacity=".65" stroke-dasharray="7 6"/>' % (ny, CR - GUT + 4, ny, A))
    o.append('<rect x="16" y="%.1f" width="%.1f" height="32" rx="8" fill="%s"/>'
             '<text x="%.1f" y="%.1f" text-anchor="middle" fill="#231d05" font-size="19" font-weight="700">%s</text>'
             % (ny - 16, nw, A, 16 + nw / 2, ny + 7, nl))
    o += arrows
    return "".join(o) + "</svg>"

# ------------------------------------------------------------------- assembly

CSS = """/* single column: thin masthead, then headline + stat line + full-bleed chart per index */
:root{
 --bg:#09090b; --panel:#0e0e11; --line:#1d1d22; --ink:#e8e8ec; --dim:#72727d;
 --up:#3ddc84; --dn:#ef5350; --mark:#e8c14a;
 --mono:'JetBrains Mono',ui-monospace,SFMono-Regular,Menlo,monospace;
 color-scheme:dark;
}
*{box-sizing:border-box}
body{background:var(--bg);color:var(--ink);font-family:var(--mono);margin:0}
.wrap{max-width:860px;margin:0 auto;padding-block:24px 48px;padding-left:16px;padding-right:16px;
 display:flex;flex-direction:column;gap:40px}
.stamp{font-size:10.5px;color:var(--dim);letter-spacing:1.4px;line-height:1.8;margin:0;
 border-bottom:1px solid var(--line);padding-bottom:14px}
.stamp b{color:var(--dn);font-weight:700}
section{display:flex;flex-direction:column;gap:10px}
h2{font-size:26px;font-weight:700;letter-spacing:-.6px;margin:0;text-wrap:balance;line-height:1.2}
h2.dn{color:var(--dn)} h2.up{color:var(--up)} h3.lean{font-size:17px;font-weight:700;margin:26px 0 0;color:#c8c8d0;letter-spacing:.2px} .lhl{font-size:18px;font-weight:700;margin:0;letter-spacing:-.3px} .lhl.dn{color:var(--dn)} .lhl.up{color:var(--up)}
.ssub{font-size:12px;color:var(--dim);margin:0}
.rail{font-size:11px;color:var(--ink);margin:2px 0 4px;line-height:2.1}
.rail em{font-style:normal;color:var(--dim);letter-spacing:.6px}
.rail .sep{color:#2e2e34}
.rail .warn{color:var(--mark)} .rail .warn em{color:var(--mark);opacity:.6}
.rail .bad{color:var(--dn);font-weight:700} .rail .bad em{color:var(--dn);opacity:.6;font-weight:400}
.plot svg{display:block;width:100%;height:auto}
.note{font-size:11px;color:var(--dim);line-height:1.85;margin:4px 0 0;max-width:70ch}
footer{border-top:1px solid var(--line);padding-top:16px;font-size:11px;color:var(--dim);
 line-height:1.9;max-width:76ch}
footer b{color:#9a9aa4;font-weight:500}
@media (max-width:520px){h2{font-size:20px} .wrap{gap:32px}}"""

DAYNAMES = ["MON", "TUE", "WED", "THU", "FRI"]


def rail(items):
    return ('<p class="rail">' + ' <span class="sep">&#183;</span> '.join(
        '<span class="s%s"><em>%s</em> %s</span>' % ((" " + c) if c else "", k, v)
        for k, v, c in items) + "</p>")


def fmt(v, dp):
    return ("%%.%df" % dp) % v if dp else str(int(round(v)))


def one(tag, ser, lv, spot, dp, dampf, sig, vw, vexflip, nobid, wk_start, cap_date,
        blend=None, extra="", pull=None, vol=None, centre=None):
    """Assemble one chart's data object, rail and note."""
    if pull is None:
        pull = pin_pull(ser[-1][1])
    # week[0] is the next trading day; its weekday is how many days already closed.
    monday = wk_start - dt.timedelta(days=wk_start.weekday())
    n_done = wk_start.weekday()
    dates = [d for d, _ in ser]
    by_date = {d: r for d, r in ser}
    actuals = []
    for i in range(n_done):
        key = (monday + dt.timedelta(days=i)).isoformat()
        if key not in by_date:                     # holiday or missing capture
            continue
        j = dates.index(key)
        prev = ser[j - 1][1]["spot"] if j else by_date[key]["spot"]
        cur = by_date[key]["spot"]
        actuals.append(dict(d=DAYNAMES[i], actual=1, close=round(cur, dp),
                            pct=(cur / prev - 1) * 100))
    n_done = len(actuals)
    gexstr = ser[-1][1]["gexstr"]
    dirs = directions(ser, gexstr, lv["pin"], spot)
    if vol is None:
        vol = vol_pct(ser)
    days, meta = project(lv, spot, sig, vw, dirs, dp, dampf, nobid, n_done, pull=pull, vol=vol,
                         centre=centre,
                         monday=monday)
    cont = meta["cont"]
    d = dict(ticker=tag, dp=dp, spot=round(spot, dp), pin=round(lv["pin"], dp),
             callwall=round(lv["callwall"], dp), putwall=round(lv["putwall"], dp),
             brk=round(lv["brk"], dp), ceilLabel="CALL WALL / PIN",
             floorLabel="PUT WALL / FLOOR", days=actuals + days,
             headline=headline(tag, lv, spot if centre is None else centre, cont or 99, nobid, ser, vexflip),
             lean=lean_directions(ser, gexstr, lv["pin"], spot if centre is None else centre),
             gexstr=gexstr,
             pinFalling=len(ser) >= 2 and [r["pin"] for _, r in ser][-4:][-1] < [r["pin"] for _, r in ser][-4:][0])
    scores = [r["score"] for _, r in ser][-5:]
    tight = lambda a, b: "bad" if abs(a - b) <= 0.0015 * spot else ""
    r = rail([("CEILING / PIN", fmt(lv["callwall"], dp), ""),
              ("FLOOR", fmt(lv["putwall"], dp), tight(spot, lv["putwall"])),
              ("BREAKDOWN", fmt(lv["brk"], dp), tight(spot, lv["brk"])),
              ("BIAS", fmt(lv["flip"], dp), "warn" if spot < lv["flip"] else ""),
              ("TYPICAL DAY", "&#177;%.2f%% (%s)" % (meta["vol_pct"], fmt(meta["one_day"], dp)), ""),
              ("SETUP SCORE", "%d &#8594; %d" % (scores[0], scores[-1]),
               "bad" if scores[-1] < scores[0] - 20 else "")])
    bits = []
    if blend:
        bits.append("Blended read: SPX %.1f%% / SPY %.1f%% by positioning strength, SPY scaled at "
                    "the %.4f basis (median of the previous five captures)." % (blend[0] * 100, blend[1] * 100, blend[2]))
    else:
        bits.append("Standalone, no blend.")
    bits.append("Ranges are centred on the close and sized from recent movement: a typical "
                "session is %.2f%% (%s), widening with each day further out."
                % (meta["vol_pct"], fmt(meta["one_day"], dp)))
    if meta["floor_inside"] and meta["ceil_inside"]:
        bits.append("Both the floor and the ceiling sit inside the first day's range, so neither "
                    "is far enough away to rely on.")
    elif meta["floor_inside"]:
        bits.append("The floor sits inside the first day's range. In testing, price closed below "
                    "the floor the very next session about one time in three.")
    elif meta["ceil_inside"]:
        bits.append("The ceiling sits inside the first day's range, so a close above it is well "
                    "within a normal session.")
    live = [x for x in days if not x.get("holiday")]
    if meta["holidays"] or meta["half_days"]:
        bits.append("%s%s" % (
            ("Market closed %s; " % ", ".join(meta["holidays"])) if meta["holidays"] else "",
            ("%s closes at 1 pm ET and counts as half a session." % ", ".join(meta["half_days"]))
            if meta["half_days"] else "ranges skip the closed day."))
    if live and live[0]["dir"] != "flat":
        bits.append("Positioning strength is %d, where the next session has reversed the last "
                    "move 21 times in 33, so the first day is marked %s."
                    % (gexstr, live[0]["dir"]))
    else:
        bits.append("No direction is marked: at this positioning strength no rule beat a coin flip.")
    if spot < lv["flip"]:
        bits.append("Spot sits %s under the bias boundary." % fmt(lv["flip"] - spot, dp))
    if vexflip:
        bits.append("Net vol exposure turned negative in this capture — used as magnitude for "
                    "band width and flagged as a regime signal.")
    if extra:
        bits.append(extra)
    return d, r, " ".join(bits), meta


def main():
    date = sys.argv[1] if len(sys.argv) > 1 else None
    files = load(date)
    cap = json.load(open(files[-1]))
    cap_date = dt.date.fromisoformat(os.path.basename(files[-1])[12:22])
    wk_start = dt.date.fromisoformat(cap["week"][0])
    wk_end = dt.date.fromisoformat(cap["week"][1])
    spx, spy, qqq = series(files, "SPX"), series(files, "SPY"), series(files, "QQQ")
    S, Y, Q = spx[-1][1], spy[-1][1], qqq[-1][1]

    # SPX / SPY blended, at the live basis and weighted by positioning strength
    # The SPY price in a capture is TradeEcho's quote at capture time, which can be
    # after hours; SPX stops at the 4 pm close. Use the basis from earlier
    # captures, and when SPY's latest price implies an SPX more than 0.25% away
    # from the close, centre the SPX ranges there. Tested 18 Sep - 20 Nov 2026:
    # in all 4 such cases the next SPX close moved toward the SPY-implied level.
    k = st.median([a[1]["spot"] / b[1]["spot"] for a, b in zip(spx[-6:-1], spy[-6:-1])
                   if a[0] == b[0]] or [S["spot"] / Y["spot"]])
    implied = Y["spot"] * k
    gapS = implied / S["spot"] - 1
    centreS = implied if abs(gapS) > 0.0025 else None
    wS = S["gexstr"] / (S["gexstr"] + Y["gexstr"])
    wY = 1 - wS
    bl = lambda fld: wS * S[fld] + wY * (Y[fld] * k)
    lvS = dict(pin=bl("pin"), callwall=bl("callwall"), putwall=bl("putwall"),
               brk=bl("brk"), flip=bl("flip"))
    vS, fS = vex_weight(spx)
    vY, fY = vex_weight(spy)
    dS, rS, nS, mS = one("SPX", spx, lvS, S["spot"], 0,
                         wS * damping(S) + wY * damping(Y),
                         wS * sigma(spx) + wY * (sigma(spy) * k), wS * vS + wY * vY,
                         fS or fY, S["buydip"] is None and Y["buydip"] is None,
                         wk_start, cap_date, blend=(wS, wY, k),
                         pull=pin_pull(S) and pin_pull(Y),
                         vol=wS * vol_pct(spx) + wY * vol_pct(spy), centre=centreS,
                         extra=("SPY's latest price (%.2f, after the close) implies SPX %s, %+.2f%% from "
                                "the index close, so the ranges are centred there; the percentages "
                                "are still against the close." % (Y["spot"], fmt(implied, 0), gapS * 100))
                         if centreS else "")
    lvY = dict(pin=Y["pin"], callwall=Y["callwall"], putwall=Y["putwall"],
               brk=Y["brk"], flip=Y["flip"])
    dY, rY, nY, mY = one("SPY", spy, lvY, Y["spot"], 2, damping(Y), sigma(spy), vY, fY,
                         Y["buydip"] is None, wk_start, cap_date,
                         extra="The same book that supplies part of the blend above, shown on its "
                               "own scale; net contracts %sK." % round(Y["netK"], 1))
    lvQ = dict(pin=Q["pin"], callwall=Q["callwall"], putwall=Q["putwall"],
               brk=Q["brk"], flip=Q["flip"])
    vQ, fQ = vex_weight(qqq)
    dQ, rQ, nQ, mQ = one("QQQ", qqq, lvQ, Q["spot"], 2, damping(Q), sigma(qqq), vQ, fQ,
                         Q["buydip"] is None, wk_start, cap_date)

    mid = wk_start.weekday() > 0
    monday = wk_start - dt.timedelta(days=wk_start.weekday())
    friday = monday + dt.timedelta(days=4)
    wk_end = max(wk_end, friday)
    stamp = ("WEEKLY EXPECTED MOVE &#183; %s&#8211;%s %s<br>DEALER EDGE %s &#183; EXPIRY %s%s<br>%s"
             % (monday.strftime("%d").lstrip("0")
                + ("" if monday.month == wk_end.month else " " + monday.strftime("%b").upper()),
                wk_end.strftime("%d").lstrip("0"),
                wk_end.strftime("%b %Y").upper(), cap_date.isoformat(), S["exp"],
                " &#183; <b>MID-WEEK REBUILD</b>" if mid else "",
                ("DAYS CLOSED SHOW ACTUALS &#183; REMAINDER PROJECTED" if mid
                 else "ALL FIVE DAYS PROJECTED" if not mS["holidays"]
                 else "%d SESSIONS PROJECTED" % (5 - len(mS["holidays"])))
                + ("".join(" &#183; %s MARKET CLOSED" % x for x in mS["holidays"]))
                + ("".join(" &#183; %s 1 PM CLOSE" % x for x in mS["half_days"]))))

    secs = []
    for d, r, note in ((dS, rS, nS), (dY, rY, nY), (dQ, rQ, nQ)):
        cls = "dn" if d["headline"] not in ("The corridor is lifting.", "The pin's still in charge.") else "up"
        lean = ""
        if d["ticker"] in ("SPX", "SPY", "QQQ"):
            lean = ('<h3 class="lean">%s &#183; (v2)</h3><p class="lhl %s">%s</p><div class="plot">%s</div>'
                    % (d["ticker"], cls, d["headline"], svg(lean_copy(d))))
        secs.append('<section><h2 class="%s">%s</h2>'
                    '<p class="ssub">%s &#183; spot %s at the %s close</p>%s'
                    '<div class="plot">%s</div><p class="note">%s</p>%s</section>'
                    % (cls, d["headline"], d["ticker"], fmt(d["spot"], d["dp"]),
                       cap_date.strftime("%A"), r, svg(d), note, lean))

    html = ("""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>Weekly Expected Move %s</title>
<meta name="claude:search" content="Weekly expected-move chart for SPX, SPY and QQQ: the projected closing range for each trading day of the week, with dealer ceiling, floor and breakdown levels. Dark single-column page with one whisker-and-box chart per index plus a second chart in the older candle colours. Also called a weekly range forecast or expected-move ladder.">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500;700&display=swap">
<style>%s</style></head><body><div class="wrap">
<p class="stamp">%s</p>
%s
<footer>
<b>SPX and SPY.</b> The first chart blends both books at the live basis and prints in index points;
the second is SPY alone in dollars. One underlying, two order books &#8212; read the blend for the
level and SPY for the cash instrument. QQQ is standalone.<br>
<b>Reading the chart.</b> The whisker is the range each day&#8217;s close is expected to land in;
percentages are against the capture&#8217;s close. The filled box is the middle of that range. A box is
green or red only where a tested direction rule applies; otherwise it is grey. Ceiling, floor and
breakdown lines are shown for reference and do not limit the range. Days already closed show the
actual close against a lighter column.<br>
<b>Where the ranges come from.</b> The typical one-session move (the larger of the 4-session and
10-session average, as a percentage) times 1.28, growing with the square root of the number of
sessions ahead. Tested on every capture from 18 Sep to 13 Nov 2026, 1 to 5 sessions ahead: the close
landed inside about 3 times in 4 (207 of 273). The earlier wall-based ranges managed 95 of the same 273.<br>
<b>Built</b> %s from dealer-edge-%s.json. Rebuilt automatically whenever a new capture lands.
</footer></div></body></html>""" % (monday.strftime("%-d %b"), CSS, stamp, "\n".join(secs),
                                    dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%MZ"),
                                    cap_date.isoformat()))
    open(OUT, "w").write(html)
    print("wrote %s  (%d bytes)" % (OUT, len(html)))
    for t, m in (("SPX", mS), ("SPY", mY), ("QQQ", mQ)):
        print("  %-4s %s" % (t, json.dumps(m)))


if __name__ == "__main__":
    main()
