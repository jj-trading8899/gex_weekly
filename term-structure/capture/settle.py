#!/usr/bin/env python3
"""Revalue a capture to the official closing prices.

TradeEcho keeps updating with after-hours prices until about 4 pm ET, so on a half day (1 pm close) the captured spot is
an after-hours quote. This moves the same positions to the official close, with each strike's vol unchanged.

Usage: python3 capture/settle.py IN.json OUT.json NVDA=141.83 TSLA=393.52 ...
The original spot and totals stay in "asCaptured", which check.py uses for the comparison with TradeEcho's own totals.
"""
import json
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import model as M

src, dst, closes = sys.argv[1], sys.argv[2], {k: float(v) for k, v in (a.split("=") for a in sys.argv[3:])}
date = M.day(os.path.basename(dst)[:10])
d = json.load(open(src))
assert set(closes) == set(d["tickers"]), "give one close per captured ticker"


def vex_unit(s, k, iv, t):
    """VEX per unit of position: gamma x spot^2 x (ln(K/S) - rate x t + iv^2 t / 2) / iv, in $M."""
    return M.unit_gamma(s, k, iv, t) * s * s * (math.log(k / s) - M.RATE * t + iv * iv * t / 2) / iv / 1e6


for t, v in d["tickers"].items():
    sn, c = M.Snap(date, t, v), closes[t]
    assert abs(c / sn.s - 1) < 0.03, f"{t}: close {c} is too far from the captured {sn.s}"
    v["asCaptured"] = {"spot": sn.s, "sums": v["sums"]}
    v["sums"], rows = dict(v["sums"]), []
    for e, rr in sn.rows.items():
        tm, sm = max(1, (M.day(e) - date).days) / 365, sn.smiles.get(e) or (sn.iv_days(8), 0, 0)
        g_sum = x_sum = 0
        for k, g, x, oi in rr:
            iv = M.smile_at(sm, math.log(k / sn.s))
            g0 = M.unit_gamma(sn.s, k, iv, tm)
            if g0 * sn.s * sn.s * iv * math.sqrt(tm) > 0.02 * sn.s:      # far strikes are too small to revalue: leave them
                q = g / g0
                g, x = round(q * M.unit_gamma(c, k, iv, tm)), round(x + q * (vex_unit(c, k, iv, tm) - vex_unit(sn.s, k, iv, tm)), 2)
            rows.append([e[5:], k if k % 1 else int(k), g, x] + ([oi] if oi is not None else []))
            g_sum += g
            x_sum += x
        v["sums"][e] = [g_sum, round(x_sum, 2)]
    v["rows"], v["spot"] = rows, c
d["settled"] = "revalued from after-hours prices to the official close"
json.dump(d, open(dst, "w"), separators=(",", ":"))
print("saved", dst, {t: [v["asCaptured"]["spot"], v["spot"]] for t, v in d["tickers"].items()})
