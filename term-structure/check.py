#!/usr/bin/env python3
"""Nightly checks. Usage: python3 check.py [data/raw/DATE.json]   (run after build.py; exits 1 if anything fails)"""
import datetime as dt
import glob
import json
import os
import statistics
import sys
from zoneinfo import ZoneInfo

import build as B
import model as M

src = sys.argv[1] if len(sys.argv) > 1 else sorted(glob.glob(os.path.join(B.DATA, "raw/*.json")))[-1]
date = os.path.basename(src)[:10]
raw, fails = json.load(open(src))["tickers"], []


def ok(name, good, note=""):
    print(("ok    " if good else "FAIL  ") + name + (f"  {note}" if note else ""))
    if not good:
        fails.append(name)


errs = [t for t, v in raw.items() if "error" in v]
ok("all tickers captured", not errs, " ".join(errs))
raw = {t: v for t, v in raw.items() if t not in errs}
stamp = {dt.datetime.fromisoformat(v["updated"].replace("Z", "+00:00")).astimezone(ZoneInfo("America/New_York")).strftime("%Y-%m-%d %H:%M")
         for v in raw.values()}
shut = "13:00" if date in M.HALF_DAYS else "16:00"
ok("data is from the close", all(s[:10] == date and s[11:] >= shut for s in stamp), f"{min(stamp)} to {max(stamp)[11:]} New York time")

vol, usd, vex, sums = [], [], [], []
for t, v in raw.items():
    sn = M.Snap(M.day(date), t, v)
    e = sn.opex
    sums.append(abs(sum(r[1] for r in sn.rows[e]) - sn.sums[e][0]) <= len(sn.rows[e]))
    vol += [100 * abs(c[0] - v["atmIv"][x]) for x, c in sn.smiles.items() if (v.get("atmIv") or {}).get(x) and (M.day(x) - sn.date).days < 30]
    te, cap = v.get("te") or {}, v.get("asCaptured") or {"spot": sn.s, "sums": sn.sums}
    if te.get("netUsdBnPer1pct"):
        mine = sum(s[0] for s in cap["sums"].values()) * cap["spot"] ** 2 * 0.01 / 1e6
        usd.append(abs(mine - te["netUsdBnPer1pct"] * 1000) / max(50, abs(mine)))
    if te.get("vexPerVolPt"):
        mine = sum(s[1] for s in cap["sums"].values()) / 100
        vex.append(abs(mine - te["vexPerVolPt"] / 1e6) / max(1, abs(mine)))
ok("opex rows add up to the totals", all(sums))
if vol:
    ok("fitted vol matches TradeEcho", statistics.median(vol) < 2, f"median gap {statistics.median(vol):.1f} pts over {len(vol)} expiries")
if usd:
    ok("dollar units match TradeEcho", max(usd) < 0.10, f"largest gap {100 * max(usd):.1f}%")
if vex:
    ok("vol units match TradeEcho", max(vex) < 0.02, f"largest gap {100 * max(vex):.2f}%")

b = json.load(open(os.path.join(B.DATA, f"built-{date}.json")))
ok("built file is for this date", b["snapshot"] == date and len(b["tickers"]) == len(raw))
ok("board changes add up", all(abs(s["now"] - s["was"] - s["price"] - s["new"] - s["window"]) < 0.35 for d in b["tickers"] if (s := d["split"])))
ok("odds are sane", all(2 <= l["odds"] <= 97 for d in b["tickers"] for l in d["levels"]))
r = b["record"]["ranges"]["replay"]
ok("range record near target", all(abs(r[h][p] - int(p)) <= 8 for h in ("1", "5") for p in ("70", "90")), str(r))
# fixed point: the 2026-12-21 snapshot must always give the same figures
H = M.History(B.load_history(M.day("2026-12-21")))
got = [round(H.signal(H.now, "NVDA")[0], 1), round(100 * H.half_width(H.now, "NVDA", 1, 70), 1), round(100 * H.odds(H.now, "AAPL", 350))]
ok("regression 2026-12-21", got == [-35.5, 3.9, 36], str(got))

print("\nlean / headline changes")
old = sorted(f for f in glob.glob(os.path.join(B.DATA, "built-*.json")) if os.path.basename(f)[6:16] < date)
prev = json.load(open(old[-1])) if old else {}
was = {d["t"]: d for d in prev.get("tickers", [])}
for d in b["tickers"]:
    q = was.get(d["t"])
    res = ""
    if q:
        x = next((n for n in ("d1_70", "d1_90") if q["rng"][n][0] <= d["spot"] <= q["rng"][n][1]), None)
        res = "| vs published range: " + {"d1_70": "inside likely", "d1_90": "inside 9 in 10", None: "OUTSIDE"}[x] + f" | was {q['leanText']}, {q['both']:+.0f}M"
    print(f"{d['t']:6s}{d['spot']:9.2f} {d['chg'] or 0:+5.1f}%  {d['leanText']:<26s}{d['both']:+7.0f}M {res}")
for h in b["headlines"]:
    print(" -", h.replace("<b>", "").replace("</b>", ""))
sys.exit(bool(fails))
