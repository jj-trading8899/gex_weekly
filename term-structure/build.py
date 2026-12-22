#!/usr/bin/env python3
"""Build the TradeEcho single-stock term-structure page from a capture snapshot.

Usage:
    python3 build.py                      # newest data/raw/*.json -> index.html
    python3 build.py data/raw/2026-12-22.json
The analytics live in model.py; this file picks what to show and writes the plain-language text.
"""
import datetime as dt
import glob
import json
import math
import os
import sys

import model as M

ROOT = os.path.dirname(os.path.abspath(__file__))
_REPO_DATA = os.path.join(ROOT, "..", "data", "term-structure")
DATA = os.path.normpath(_REPO_DATA) if os.path.isdir(_REPO_DATA) else os.path.join(ROOT, "data")
NAMES = {"NVDA": "Nvidia", "TSLA": "Tesla", "AAPL": "Apple", "AMZN": "Amazon", "GOOGL": "Alphabet",
         "AVGO": "Broadcom", "TSM": "Taiwan Semiconductor", "AMD": "AMD", "META": "Meta", "MSFT": "Microsoft"}
LEANS = {"swingBelow": "Big swings, below flip", "swing": "Big swings likely", "flat": "Balanced",
         "steadyBelow": "Steadier, but below flip", "steady": "Steadier"}


# ---------- text helpers ----------
def usd(x, sign=True):
    a = abs(x)
    body = f"${a / 1000:.2f}B" if a >= 1000 else f"${a:.0f}M" if a >= 9.95 else f"${a:.1f}M"
    return (("+" if x >= 0 else "−") if sign else "") + body


def px(x):
    return f"${x:.0f}" if x == int(x) else f"${x:g}"


def dm(d):
    d = M.day(d) if isinstance(d, str) else d
    return f"{d.day} {d:%b}"


def join(xs):
    xs = [f"<b>{x}</b>" for x in xs]
    return xs[0] if len(xs) == 1 else " and ".join(xs) if len(xs) == 2 else ", ".join(xs[:-1]) + " and " + xs[-1]


def load_history(snap_date):
    out = []
    for f in sorted(glob.glob(os.path.join(DATA, "raw/*.json"))):
        d = os.path.basename(f)[:10]
        if d <= snap_date.isoformat():
            out.append((d, json.load(open(f))["tickers"]))
    return out


def load_events(snap_date):
    """Known dates from data/events.json ({"NVDA": [{"date": "2027-02-24", "what": "earnings after the close"}]})."""
    f, out = os.path.join(DATA, "events.json"), {}
    if os.path.exists(f):
        for t, evs in json.load(open(f)).items():
            for e in evs:
                if snap_date <= M.day(e["date"]) <= snap_date + dt.timedelta(days=7):
                    out[t] = {"date": dm(e["date"]), "what": e["what"]}
    return out


# ---------- levels ----------
def by_strike(sn, exps):
    """Net $M per 1% at each strike, summed over the given expiries: {strike: [net, part expiring within 3 sessions]}"""
    soon = M.add_sessions(sn.date, 3).isoformat()
    out = {}
    for e in exps:
        for k, g, *_ in sn.rows[e]:
            c = out.setdefault(k, [0.0, 0.0, None])
            c[0] += g * sn.usd
            if e <= soon:
                c[1] += g * sn.usd
                c[2] = e
    return out


def levels(H, i, t, agg):
    """Up to four reference strikes a side. Positioning picks them; the odds come from distance and implied vol only,
    because positioning size added nothing to the odds when tested."""
    s = H.snaps[i, t].s
    near = {k: v for k, v in agg.items() if abs(k / s - 1) <= 0.15}
    top = max((v[0] for v in near.values() if v[0] > 0), default=0)
    bot = max((-v[0] for v in near.values() if v[0] < 0), default=0)
    pick = {}
    up = {k: v[0] for k, v in near.items() if k > s * 1.003}
    dn = {k: v[0] for k, v in near.items() if k < s * 0.997}
    for side in (up, dn):
        pos = {k: v for k, v in side.items() if v > 0 and v >= 0.08 * top}
        neg = {k: v for k, v in side.items() if v < 0 and -v >= 0.25 * bot}
        if pos:
            pick[max(pos, key=pos.get)] = 1
            big = [k for k, v in pos.items() if v >= 0.25 * top]
            if big:
                pick[min(big, key=lambda k: abs(k - s))] = 1
        for k in sorted(neg, key=neg.get)[:2 if side is dn else 1]:
            pick[k] = 1
    hi5 = H.half_width(i, t, M.HORIZON, 70)
    out = []
    for k in sorted(pick, reverse=True):
        v, soon, e = agg[k]
        out.append({"k": k, "m": round(v, 1), "odds": round(100 * H.odds(i, t, k)), "dist": round(100 * (k / s - 1), 1),
                    "in5": abs(k / s - 1) <= hi5,
                    "fades": dm(e) if e and soon * v > 0 and abs(soon) >= 0.5 * abs(v) else None})
    return out


def opex_row(H, i, t, e):
    sn = H.snaps[i, t]
    sg = H.signal(i, t, e)
    if not sg:
        return {"e": dm(e), "listed": False}
    rows = [(k, g * sn.usd) for k, g, *_ in sn.rows.get(e, []) if abs(k / sn.s - 1) <= 0.15]
    top = lambda side, sgn: max(((k, m) for k, m in rows if side(k) and m * sgn > 0), key=lambda r: r[1] * sgn, default=None)
    f = lambda r: [r[0], round(r[1], 1)] if r else None
    above, below = (lambda k: k > sn.s * 1.003), (lambda k: k < sn.s * 0.997)
    return {"e": dm(e), "listed": True, "board": round(sg[0], 1), "both": round(sg[2], 1), "strikes": bool(rows),
            "flat": abs(sg[2]) <= M.FLAT * sn.gross(e),
            "posUp": f(top(above, 1)), "posDn": f(top(below, 1)), "negUp": f(top(above, -1)), "negDn": f(top(below, -1))}


def matrix(sn, exps, band):
    """Strike by expiry, $M per 1%: the strikes that matter most inside the 5-session stretch range."""
    cells = {}
    for e in exps:
        for k, g, *_ in sn.rows.get(e, []):
            if abs(k / sn.s - 1) <= max(band, 0.06):
                cells.setdefault(k, {})[e] = round(g * sn.usd, 1)
    keep = sorted(cells, key=lambda k: -max(abs(x) for x in cells[k].values()))[:16]
    return {"cols": [dm(e) for e in exps], "rows": [[k, [cells[k].get(e) for e in exps]] for k in sorted(keep, reverse=True)]}


# ---------- one ticker ----------
def ticker(H, i, t, events):
    sn, o = H.snaps[i, t], H.obs[i, t]
    prev = max((j for (j, tt) in H.snaps if tt == t and j < i), default=None)
    g, v, both = H.signal(i, t)
    gross = sn.gross(sn.opex) or 1
    flat = abs(both) <= M.FLAT * gross
    z = M.flip_zone(H, i, t)
    below = bool(z and z["pos"] == "below")
    lean = "flat" if flat else ("swingBelow" if below else "swing") if both < 0 else ("steadyBelow" if below else "steady")
    rng = {}
    for h in (1, M.HORIZON):
        for p in (70, 90):
            w = H.half_width(i, t, h, p)
            rng[f"d{h}_{p}"] = [round(sn.s * (1 - w), 2), round(sn.s * (1 + w), 2), round(100 * w, 1)]
    agg = by_strike(sn, sn.through)
    lv = levels(H, i, t, agg)
    sc = M.split_change(H, i, t)
    c = sn.smiles.get(sn.opex)
    p = H.snaps.get((prev, t)) if prev is not None else None
    ivp = None
    if p:                                  # like with like: TradeEcho's own vol on both days, else the fitted one
        te = sn.atm_te and p.atm_te
        ivp = (sn.iv_days(8, sn.atm_te if te else sn.atm_fit) or 0) - (p.iv_days(8, p.atm_te if te else p.atm_fit) or 0)
    band = rng["d5_90"][2] / 100
    exps = sn.through + ([sn.opex2] if sn.opex2 in sn.sums else [])
    strip = []
    for e in exps:
        sg = H.signal(i, t, e)
        strip.append({"e": dm(e), "opex": e in (sn.opex, sn.opex2), "board": round(sg[0], 1), "both": round(sg[2], 1),
                      "iv": round(100 * sn.atm[e]) if e in sn.atm else round(100 * sn.atm_fit[e]) if e in sn.atm_fit else None})
    d = {"t": t, "name": NAMES.get(t, ""), "spot": sn.s, "chg": round(100 * (sn.s / p.s - 1), 1) if p else None,
         "lean": lean, "leanText": LEANS[lean],
         "board": round(g, 1), "vol": round(v, 1), "both": round(both, 1), "gross": round(gross, 1),
         "beta": round(H.beta(i, t), 2), "vexPt": round(sn.vex_pt(sn.opex), 1),
         "split": {k: (round(x, 1) if isinstance(x, float) else x) for k, x in sc.items() if k != "top"} if sc else None,
         "top": [sc["top"][0], round(sc["top"][1], 1)] if sc and sc["top"] else None,
         "iv": {"week": round(100 * o["iv8"]), "opex": round(100 * sn.atm[sn.opex]) if sn.opex in sn.atm else None,
                "chg": round(100 * ivp, 1) if ivp is not None else None,
                "recent": round(100 * o["rec"] * 1.25 * math.sqrt(252)),
                "skew": round(100 * (M.smile_at(c, -0.05) - M.smile_at(c, 0.05)), 1) if c else None},
         "rng": rng, "flip": {k: (round(x, 1) if isinstance(x, float) else x) for k, x in z.items()} if z else None,
         "levels": lv, "strip": strip, "opex": [opex_row(H, i, t, sn.opex), opex_row(H, i, t, sn.opex2)],
         "strikes": [[k, round(x[0], 1)] for k, x in sorted(agg.items()) if abs(k / sn.s - 1) <= band * 1.12 and abs(x[0]) >= 0.05],
         "matrix": matrix(sn, exps, band), "event": events.get(t)}
    if d["split"]:
        d["split"]["e"] = dm(d["split"]["e"])
    d["nearer"] = round(H.nearer(i, t), 1)
    d["why"] = why(d, sn, H.conflict() if both < 0 < both + d["nearer"] else None)
    return d


def why(d, sn, clash=None):
    g, v, both = d["board"], d["vol"], d["both"]
    if d["lean"] == "flat":
        a = f"The board is {usd(g)} per 1% move and the vol effect is {usd(v)}, so dealers aren't pushing it much either way."
    elif g > 0 > both:
        a = (f"The board alone is {usd(g)} per 1% move, but the vol effect ({usd(v)}) outweighs it: "
             "it only steadies price while vol stays calm.")
    elif both < 0:
        a = (f"Dealer hedging adds to moves: into {dm(sn.opex)} they would sell about {usd(abs(both), False)} for every 1% drop "
             "and buy as much for every 1% rise, vol effect included.")
        if clash and clash["n"] >= 10 and clash["ratio"] > 1:
            a += (f" The nearer expiries lean the other way ({usd(d['nearer'])}), but in {clash['n']} past cases like this "
                  f"the next move was still {clash['ratio']:.2f}× what options implied.")
    else:
        a = (f"Dealer hedging leans against moves: into {dm(sn.opex)} they would buy about {usd(both, False)} for every 1% drop "
             "and sell as much for every 1% rise, vol effect included.")
    f = d["flip"]
    if f:
        z = f"${f['lo']:.0f}–{f['hi']:.0f}"
        a += {"below": f" It closed below its flip zone ({z}).", "in": f" It closed inside its flip zone ({z}).",
              "above": f" It closed above its flip zone ({z})."}[f["pos"]]
    return a


# ---------- headlines ----------
def headlines(ds, opex, opex2):
    out = []
    w = min(ds, key=lambda d: d["both"])
    r = w["rng"]["d1_70"]
    if w["both"] < 0 and w["lean"] != "flat":
        neg = [d for d in ds if d["both"] < 0 and d["lean"] != "flat" and d is not w]
        line = (f"<b>{w['t']}</b> is the one to watch. Its board adds the most to moves, at {usd(w['both'])} per 1% move "
                f"with the vol effect. Likely range for the next close: ${r[0]:.0f}–{r[1]:.0f}.")
        if neg:
            line += f" {join([d['t'] for d in neg])} {'is' if len(neg) == 1 else 'are'} also set up for bigger swings."
    else:
        line = (f"No board is adding to moves tonight. <b>{w['t']}</b> has the least support from positioning, "
                f"at {usd(w['both'])} per 1% move.")
    out.append(line)
    st = sorted((d for d in ds if d["lean"].startswith("steady")), key=lambda d: -d["both"])[:2]
    if st:
        out.append(f"{join([d['t'] for d in st])} {'has' if len(st) == 1 else 'have'} the steadiest board{'s' if len(st) > 1 else ''} "
                   f"into {dm(opex)}, at " + (" and ".join(dict.fromkeys(usd(d["both"]) for d in st)))
                   + (" each" if len(st) == 2 and usd(st[0]["both"]) == usd(st[1]["both"]) else "") + " per 1% move.")
    ch = [d for d in ds if d["split"]]
    if ch:
        n = max(ch, key=lambda d: abs(d["split"]["new"]))
        k, m = n["top"]
        if abs(n["split"]["new"]) >= 0.03 * n["gross"]:
            line = (f"<b>{n['t']}</b> saw the biggest real change in positions, {usd(n['split']['new'])} per 1% move, "
                    f"led by {usd(m)} at {px(k)}.")
        else:
            line = "No name saw much real change in positions today."
        mv = [d["t"] for d in ch if d is not n and abs(d["split"]["price"]) + abs(d["split"]["window"]) > 2 * abs(d["split"]["new"])
              and abs(d["split"]["now"] - d["split"]["was"]) > 0.03 * d["gross"]]
        if mv:
            line += f" The board changes in {join(mv)} came mostly from the stock moving and time passing, not new positions."
        out.append(line)
    fl = [d for d in ds if d["board"] > 0 and (d["both"] < 0 or d["lean"] == "flat")]
    if fl:
        one = len(fl) == 1
        out.append(f"{join([d['t'] for d in fl])} {'looks' if one else 'look'} positive on positioning alone, but the vol effect "
                   f"cancels it, so {'it steadies' if one else 'they steady'} only while vol stays calm.")
    ds_iv = [d for d in ds if d["iv"]["opex"]]
    rich = sorted((d for d in ds_iv if d["iv"]["opex"] <= 0.75 * d["iv"]["recent"]), key=lambda d: d["iv"]["opex"] / d["iv"]["recent"])
    dear = sorted((d for d in ds_iv if d["iv"]["opex"] >= 1.25 * d["iv"]["recent"]), key=lambda d: -d["iv"]["opex"] / d["iv"]["recent"])[:3]
    if dear:
        out.append("Options price in more movement than " + join([d["t"] for d in dear]) + " has shown lately ("
                   + ", ".join(f"{d['iv']['opex']}% implied vol against {d['iv']['recent']}% recent" for d in dear) + "). Check for a coming event.")
    elif rich:
        out.append("Options expect things to calm down in " + join([d["t"] for d in rich[:3]]) + ": "
                   + ", ".join(f"{d['iv']['opex']}% implied vol against {d['iv']['recent']}% recent" for d in rich[:3]) + ".")
    two = [d for d in ds if d["opex"][1]["listed"] and not d["opex"][1]["flat"]]
    a = [d["t"] for d in two if d["both"] < 0 < d["opex"][1]["both"] and d["lean"] != "flat"]
    b = [d["t"] for d in two if d["both"] > 0 > d["opex"][1]["both"] and d["lean"] != "flat"]
    if a or b:
        bits = ([f"{join(a)} turn{'s' if len(a) == 1 else ''} from adding to moves to damping them"] if a else []) + \
               ([f"{join(b)} turn{'s' if len(b) == 1 else ''} from damping moves to adding to them"] if b else [])
        out.append(f"Looking on to the {dm(opex2)} opex, " + "; ".join(bits) + ".")
    return out


def last_check(H, i):
    """How the newest close landed against the ranges this model gave at the previous snapshot."""
    j = max((q for q, _ in H.snaps if q < i), default=None)
    if j is None or i - j != 1:
        return None
    rows = []
    for t in H.px:
        if (j, t) in H.snaps and (i, t) in H.snaps:
            s0, s1 = H.snaps[j, t].s, H.snaps[i, t].s
            r = abs(s1 / s0 - 1)
            w70, w90 = H.half_width(j, t, 1, 70), H.half_width(j, t, 1, 90)
            rows.append({"t": t, "move": round(100 * (s1 / s0 - 1), 1), "w70": round(100 * w70, 1), "w90": round(100 * w90, 1),
                         "res": "likely" if r <= w70 else "stretch" if r <= w90 else "outside"})
    return {"from": dm(H.snaps[j, rows[0]["t"]].date), "rows": rows}


def main():
    src = sys.argv[1] if len(sys.argv) > 1 else sorted(glob.glob(os.path.join(DATA, "raw/*.json")))[-1]
    snap = json.load(open(src))
    date = M.day(os.path.basename(src)[:10])
    H = M.History(load_history(date))
    i, events = H.now, load_events(date)
    for t, v in snap["tickers"].items():
        if "error" in v:
            print(f"skip {t}: {v['error']}")
    ds = [ticker(H, i, t, events) for t in snap["tickers"] if (i, t) in H.snaps]
    opex = M.next_opex(date)
    opex2 = M.next_opex(opex)
    end = M.add_sessions(date, M.HORIZON)
    closed = [d for d in sorted(M.HOLIDAYS) if date < d <= end]
    payload = {"snapshot": date.isoformat(), "date": f"{date:%a} {dm(date)} {date.year}",
               "updated": max(v.get("updated", "") for v in snap["tickers"].values() if "error" not in v),
               "capturedAt": snap["capturedAt"], "opex": dm(opex), "opex2": dm(opex2), "nextOpex": opex.isoformat(),
               "next": dm(M.add_sessions(date, 1)), "end": dm(end), "closed": [dm(d) for d in closed],
               "live": dm(M.LIVE_SINCE), "headlines": headlines(ds, opex, opex2), "tickers": ds,
               "record": H.record(), "check": last_check(H, i), "history": len({q for q, _ in H.snaps})}
    tpl = open(os.path.join(ROOT, "template.html")).read()
    out = os.path.join(ROOT, "index.html")
    data = json.dumps(payload, separators=(",", ":"), ensure_ascii=False).replace("</", "<\\/")
    open(out, "w").write(tpl.replace("/*__PAYLOAD__*/null", data))
    json.dump(payload, open(os.path.join(DATA, f"built-{date.isoformat()}.json"), "w"), indent=1, ensure_ascii=False)
    print(f"built {out} from {os.path.basename(src)} · {len(ds)} tickers · opex {opex} and {opex2}")


if __name__ == "__main__":
    main()
